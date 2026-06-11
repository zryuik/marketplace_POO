-- Executar no SQL Editor do Supabase Dashboard

-- 1. Profiles (vincula auth.users a admin/cliente)
CREATE TABLE IF NOT EXISTS profiles (
  id UUID REFERENCES auth.users PRIMARY KEY,
  email TEXT NOT NULL,
  role TEXT CHECK (role IN ('admin', 'cliente')) DEFAULT 'cliente',
  created_at TIMESTAMPTZ DEFAULT now()
);

ALTER TABLE profiles ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Usuarios veem seu proprio profile"
  ON profiles FOR ALL
  USING (auth.uid() = id);

-- 2. Vendedores
CREATE TABLE IF NOT EXISTS vendedores (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  nome TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,
  created_at TIMESTAMPTZ DEFAULT now()
);

ALTER TABLE vendedores ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Todos podem ver vendedores"
  ON vendedores FOR SELECT USING (true);

CREATE POLICY "Admin pode gerenciar vendedores"
  ON vendedores FOR ALL USING (
    EXISTS (SELECT 1 FROM profiles WHERE id = auth.uid() AND role = 'admin')
  );

-- 3. Produtos
CREATE TABLE IF NOT EXISTS produtos (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  nome TEXT NOT NULL,
  preco DECIMAL(10,2) NOT NULL,
  vendedor_id UUID REFERENCES vendedores(id),
  created_at TIMESTAMPTZ DEFAULT now()
);

ALTER TABLE produtos ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Todos podem ver produtos"
  ON produtos FOR SELECT USING (true);

CREATE POLICY "Admin pode gerenciar produtos"
  ON produtos FOR ALL USING (
    EXISTS (SELECT 1 FROM profiles WHERE id = auth.uid() AND role = 'admin')
  );

-- 4. Pedidos
CREATE TABLE IF NOT EXISTS pedidos (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  comprador_nome TEXT NOT NULL,
  comprador_email TEXT NOT NULL,
  comprador_user_id UUID REFERENCES profiles(id),
  total DECIMAL(10,2) NOT NULL,
  status TEXT DEFAULT 'pendente' CHECK (status IN ('pendente', 'pago', 'confirmado')),
  metodo_pagamento TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);

ALTER TABLE pedidos ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Cliente ve seus pedidos, admin ve todos"
  ON pedidos FOR SELECT USING (
    comprador_user_id = auth.uid() OR
    EXISTS (SELECT 1 FROM profiles WHERE id = auth.uid() AND role = 'admin')
  );

CREATE POLICY "Cliente cria seus pedidos"
  ON pedidos FOR INSERT WITH CHECK (
    comprador_user_id = auth.uid()
  );

CREATE POLICY "Admin atualiza pedidos"
  ON pedidos FOR UPDATE USING (
    EXISTS (SELECT 1 FROM profiles WHERE id = auth.uid() AND role = 'admin')
  );

-- 5. Itens do pedido
CREATE TABLE IF NOT EXISTS itens_pedido (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  pedido_id UUID REFERENCES pedidos(id) ON DELETE CASCADE,
  produto_id UUID REFERENCES produtos(id),
  quantidade INT NOT NULL,
  subtotal DECIMAL(10,2) NOT NULL
);

ALTER TABLE itens_pedido ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Acesso via pedido"
  ON itens_pedido FOR ALL USING (
    EXISTS (SELECT 1 FROM pedidos WHERE id = pedido_id AND (
      comprador_user_id = auth.uid() OR
      EXISTS (SELECT 1 FROM profiles WHERE id = auth.uid() AND role = 'admin')
    ))
  );

-- 6. Avaliacoes
CREATE TABLE IF NOT EXISTS avaliacoes (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  produto_id UUID REFERENCES produtos(id),
  comprador_nome TEXT NOT NULL,
  nota INT CHECK (nota BETWEEN 1 AND 5),
  comentario TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);

ALTER TABLE avaliacoes ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Todos podem ver avaliacoes"
  ON avaliacoes FOR SELECT USING (true);

CREATE POLICY "Clientes podem criar avaliacoes"
  ON avaliacoes FOR INSERT WITH CHECK (
    EXISTS (SELECT 1 FROM profiles WHERE id = auth.uid() AND role = 'cliente')
  );

-- 7. Trigger para criar profile automaticamente apos signup
CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS TRIGGER AS $$
BEGIN
  INSERT INTO public.profiles (id, email, role)
  VALUES (NEW.id, NEW.email, 'cliente');
  RETURN NEW;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

DROP TRIGGER IF EXISTS on_auth_user_created ON auth.users;
CREATE TRIGGER on_auth_user_created
  AFTER INSERT ON auth.users
  FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();

-- 8. Inserir admin padrao (rodar APOS criar usuario no dashboard Auth)
-- SELECT * FROM profiles; -- verificar o ID do admin
-- UPDATE profiles SET role = 'admin' WHERE email = 'admin@marketplace.com';
