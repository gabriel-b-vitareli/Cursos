# 🐘 Guia Prático de Configuração e Gerenciamento do PostgreSQL

![Postgres](https://img.shields.io/badge/postgres-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)

## 📊 Status e Acesso ao Banco de Dados

Para verificar o status e detalhes dos clusters do PostgreSQL em execução:

```bash
pg_lsclusters
```

### Acesso via Socket Local (sem senha)

Para acessar o terminal interativo do PostgreSQL como superusuário do sistema:

```bash
sudo -u postgres psql
```

> 💡 **| Dica:** Para sair do *prompt* do PostgreSQL a qualquer momento, digite `\q` e pressione `Enter`.

---

## 🔑 Alteração de Senha

No terminal interativo do PostgreSQL (`psql`), execute o seguinte comando para redefinir a senha:

```sql
ALTER USER postgres PASSWORD 'novasenha';
```

> ⚠️ **| Observações de Sintaxe SQL:**
> * **Aspas simples:** O PostgreSQL aceita **apenas** aspas simples (`'`) para valores do tipo texto (*strings*).
> * **Ponto e vírgula:** Toda instrução SQL precisa ser finalizada com ponto e vírgula (`;`).

Se a senha for alterada com sucesso, a seguinte mensagem de confirmação será exibida:

```text
ALTER ROLE
```

### Conectando ao Postgres:

Após a alteração, utilizar o seguinte comando para conectar-se via endereço IP:

```bash
sudo psql -h 127.0.0.1 -U postgres
```

---

## ⚙️ Configurações Iniciais e Acesso Remoto

### Para permitir que o banco de dados receba conexões de outros endereços IP:

1. **Navegue até a pasta do PostgreSQL:**
   ```bash
   cd /etc/postgresql/18/main/
   ```

2. **Abra o arquivo de configuração para edição:**
   ```bash
   sudo nano postgresql.conf
   ```

3. **Habilite a escuta de conexões externas:**
   Localize a linha do parâmetro e ajuste para:
   ```ini
   listen_addresses = '*'
   ```

### Para permitir que máquinas na rede consigam se conectar à Database:

1. **Navegue até a pasta do PostgreSQL:**
    ```bash
    cd /etc/postgresql/18/main/
    ```

2. **Abra o arquivo de configuração para edição:**
    ```bash
    sudo nano pg_hba.conf
    ```
3. **Ir para o fim da página e adicionar as duas seguintes linhas:**
    ```
    host    all             all             0.0.0.0/24              scram-sha-256
    host    all             all             10.87.47.0/24           scram-sha-256
    ```
    > ⚠️ **| Observação:** A identação precisa ser exatamente igual, sem alterações.

    O resultado final deve ficar assim:

    ![Print de Exemplo](replication.png)

    > 💡 **| Dica:** Para sair do nano (editor de texto do terminal), pressione `CTRL + X` e, se solicitado, pressionar `Y` e então `ENTER`. 

---

## 💾 Criando a Database

Primeiro, vemos as databases já criadas no servidor com o comando `\l` .

Para criar um banco de dados, usamos o comando:

```sql
CREATE DATABASE cidades;
```

Se a database for criada com sucesso, a mensagem `CREATE DATABASE` será mostrada.


## 💻 Conectando a Database com o VSCode

Utilizaremos a extensão [PostgreSQL](https://marketplace.visualstudio.com/items?itemName=ckolkman.vscode-postgres) por Chris Kolkman.

1. Clicar em "Add Connection" no menu do plugin
2. Adicionar o IP da máquina da Database (no nosso caso, `192.168.10.19` )
3. Colocar o nome de usuário `postgres`
4. Inserir a senha (criada anteriormente)
5. Colocar o número de porta `5432`
6. Selecionar a opção "Standard Connection"
7. Selecionar qual database se conectar
8. Colocar novamente o IP da database e clicar em Enter


---

## 🛠️ Comandos Úteis para CLI Linux

| Comando | Descrição |
| :--- | :--- |
| `htop` | Gerenciador de tarefas e monitor interativo de recursos em tempo real no terminal. |
