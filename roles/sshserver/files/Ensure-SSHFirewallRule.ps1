# Se houver necessidade de limitar o acesso apenas para o
# controlador Ansible, substitua RemoteAddress pelo endereço
# IP do controlador.
$rule = @{
    Name          = 'OpenSSH-Server-In-TCP'
    PolicyStore   = 'PersistentStore'
    Direction     = 'Inbound'
    Action        = 'Allow'
    Protocol      = 'TCP'
    LocalPort     = 22
 #   RemoteAddress = '192.168.56.8'
    Profile       = 'Private'
    Enabled       = 'True'
    ErrorAction   = 'Stop'
}

$exists = Get-NetFirewallRule -Name $rule.Name `
    -PolicyStore $rule.PolicyStore -ErrorAction SilentlyContinue

if ($exists) {
    Set-NetFirewallRule @rule | Out-Null
} else {
    New-NetFirewallRule @rule -DisplayName 'OpenSSH Server (sshd)' |
        Out-Null
}
