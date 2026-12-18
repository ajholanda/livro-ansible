# Automação de Sistemas com Ansible

# Automação de Sistemas com Ansible

[![Molecule CI](https://github.com/ajholanda/livro-ansible/actions/workflows/tests.yml/badge.svg)](https://github.com/ajholanda/livro-ansible/actions/workflows/tests.yml)
[![Licença CC0 1.0](https://img.shields.io/badge/licen%C3%A7a-CC0%201.0-blue)](https://github.com/ajholanda/livro-ansible/blob/main/LICENSE)

Este repositório contém recursos de aprendizagem relacionados ao [Ansible](https://www.ansible.com/).
O [Vagrant](https://www.vagrantup.com/) é usado para criar ambientes do controlador e dos hosts gerenciados.

Os trechos delimitados pelos comentários `BEGIN REPO-ONLY` e `END REPO-ONLY` fazem parte da versão completa dos exemplos disponível no repositório, mas são omitidos no livro por não serem essenciais à apresentação do conceito.

## Ambiente de execução

Para criar o ambiente de execução devemos:

- Instalar o [Virtual Box](https://www.virtualbox.org/);
- Instalar o [Vagrant](https://www.vagrantup.com/);
- Clonar este [repostório](https://github.com/ajholanda/livro-ansible.git);
- Executar o Vagrant usando o terminal dentro do repositório local:

```bash
vagrant up
```

- Conectar no host controlador (senha=`vagrant`, se for solicitada):

```bash
vagrant ssh ansible
```

- Entrar no diretório do projeto:

```bash
cd livro/
```

**Importante:** A máquina virtual Windows vem desabilitada por padrão devido ao seu tamanho. Para testar os hosts com sistema **Windows**, retire os comentários das linhas com as configurações da máquina virtual Windows no arquivo [Vagrantfile](Vagrantfile), recarregue o ambiente com `vagrant up`.

Com o ambiente pronto, os comandos dos exemplos do livro estão reunidos,
organizados por capítulo e acompanhados de uma breve explicação, em
[comandos.md](docs/comandos.md). Consulte esse arquivo para localizar
o comando correspondente a cada capítulo e execute-o no diretório do projeto.

⚠️ **Avisos:**

- O arquivo com a máquina virtual do Windows é muito grande e seu
download e alguns comandos do Vagrant podem demorar muito dependendo
da configuração de rede e do computador em que as máquinas virtuais estão sendo executadas.

- Os ambientes do Vagrant foram testados. Porém, problemas
com as máquinas virtuais durante o carregamento (`vagrant up`) ainda podem ocorrer. A maior parte dos problemas é bem relatada nas páginas de
grupos de discussão. Em último caso, a reconstrução das máquinas
virtuais pode solucionar a maior parte dos problemas:

```
vagrant halt
vagrant destroy
vagrant up
```

- Para executar o caso de uso relacionado ao gerenciamento de contêineres na nuvem, é necessário ter uma conta no provedor [AWS](https://aws.amazon.com/).

### Fatos relacionados aos hosts

A tabela a seguir apresenta um conjunto de fatos coletados pelo Ansible dos hosts do inventário [hosts.ini](hosts.ini). Os atributos `system`, `os_family` e `distribution`, armazenados na estrutura `ansible_facts`, descrevem o sistema operacional de cada host. As máquinas virtuais do Vagrant são reutilizadas para economizar memória.
A última coluna lista o nome da máquina virtual associada ao *hostname*.


| *hostname*      | `system` | `os_family` | `distribution` | nome da VM  |
| --------------- | -------- | ----------- | -------------- | ---------   |
| `db`            | Linux    | Debian      | Debian         | `debian`    |
| `docker`        | Linux    | Debian      | Ubuntu         | `ansible`   |
| `lab[01:03]`    | Linux    | Debian      | Ubuntu         | `ansible`   |
| `nas`           | Linux    | Debian      | Debian         | `debian`    |
| `off1`          | Win32NT  | Windows     | --             | `windows`   |
| `simula`        | Linux    | Debian      | Ubuntu         | `ansible`   |
| `ti1`           | Linux    | Debian      | Ubuntu         | `ansible`   |
| `w3`            | Linux    | RedHat      | Almalinux      | `almalinux` |
| `web`           | Linux    | Debian      | Debian         | `debian`    |

> **Apenas no repositório:** o grupo `lab` inclui o host `winlab` (Windows), para permitir testes com hosts Windows em ambiente de laboratório; e o grupo `ti` inclui o host `ti2` (AlmaLinux), para permitir testes com a distribuição AlmaLinux. Esses hosts são delimitados pelos comentários `BEGIN REPO-ONLY` e `END REPO-ONLY` no arquivo [hosts.ini](hosts.ini) e não constam nos exemplos do livro.

## ⭐ *Roles* provenientes do Ansible Galaxy

Os roles provenientes do Ansible Galaxy citados no livro são listados a seguir:

- [ajholanda.googlechrome](https://galaxy.ansible.com/ui/standalone/roles/ajholanda/googlechrome/) [[Github](https://github.com/ajholanda/ansible_role_googlechrome)]
- [ajholanda.vscode](https://galaxy.ansible.com/ui/standalone/roles/ajholanda/vscode/) [[Github](https://github.com/ajholanda/ansible_role_vscode)]
- [ajholanda.x2goclient](https://galaxy.ansible.com/ui/standalone/roles/ajholanda/x2goclient/) [[Github](https://github.com/ajholanda/ansible_role_x2goclient)]

## Versões dos programas, pacotes Python e coleções

As versões dos principais programas, pacotes Python e coleções usados nos exemplos são apresentadas a seguir, separadas por ambiente:

- Ansible:

| nome                    | versão   |
| ----------------------- | -------- |
| Python                  | 3.10.12  |
| `ansible-core`          | 2.16.19  |
| `ansible-lint`          | 26.11.1  |
| `ansible.posix`         | 2.2.2    |
| `community.general`     | 11.4.9   |
| `ansible.mariadb`       | 6.0.2    |

- AWS:

| nome                    | versão   |
| ----------------------- | -------- |
| `awscli`                | 1.46.2   |
| `boto3`                 | 1.43.120 |
| `botocore`              | 1.43.120 |
| `amazon.aws`            | 10.3.2   |

- AWX: 24.6.1 — consulte [awx.md](docs/awx.md) para instruções de gerenciamento.

- Docker:

| nome                          | versão   |
| ----------------------------- | -------- |
| Docker                        | 29.9.2   |
| `community.docker`            | 4.8.9    |

- *Execution Environment*:

| nome                          | versão   |
| ----------------------------- | -------- |
| `ansible-builder`             | 3.1.1    |
| `ansible-navigator`           | 26.10.0  |

- Molecule:

| nome                          | versão   |
| ----------------------------- | -------- |
| `molecule`                    | 26.10.0  |
| `molecule-plugins`            | 26.10.12 |
| `pytest-testinfra`            | 10.2.2   |

- Windows:

| nome                    | versão   |
| ----------------------- | -------- |
| `ansible.windows`       | 3.9.2    |
| `chocolatey.chocolatey` | 1.5.3    |
| `community.windows`     | 3.3.0    |

Para exibir as versões dos programas, pacotes e coleções, execute o comando
a seguir na máquina virtual `ansible`:

```
(ansible-venv) vagrant@ansible:~/livro$ make versions
```

## Informações complementares

As informações complementares ampliam o conteúdo apresentado no livro,
mas não foram incluídas diretamente em seu texto, por serem
facilmente encontradas por meio de sistemas de busca ou
apresentarem grande variabilidade conforme o sistema operacional
ou a distribuição Linux utilizada.

### Instalação

Os *links* dos guias de instalação dos programas usados no livro são listados a seguir:

- [Ansible](https://docs.ansible.com/ansible/latest/installation_guide/intro_installation.html);

- [ansible-lint](https://ansible.readthedocs.io/projects/lint/installing/#installing-the-latest-version);

- [Ansible Molecule](https://ansible.readthedocs.io/projects/molecule/installation/);

- [Chocolatey](https://chocolatey.org/install) (Windows);

- [yamllint](https://yamllint.readthedocs.io/en/stable/quickstart.html#installing-yamllint).

### Autenticação

- Guia de manipulação de chaves públicas para autenticação SSH sem senha. [[English](https://help.ubuntu.com/community/SSH/OpenSSH/Keys)]

### ☑️ Inventário dinâmico

- [Gists com os comandos para gerenciamento de *tokens* do usuário Ansible no Proxmox e inventário dinâmico de consulta](https://gist.github.com/ajholanda/3d7294b6f339165f00a0e66aca14ef01).

### 👍 Boas práticas

- Recomendações de boas práticas para o Ansible.[[English](https://redhat-cop.github.io/automation-good-practices/)]

## 🤝 Contribuição

Qualquer contribuição é bem-vinda. Basta abrir uma [solicitação de correção](https://github.com/ajholanda/ansible-automacao-ti/issues) ou enviar a [correção](https://github.com/ajholanda/ansible-automacao-ti/pulls).
