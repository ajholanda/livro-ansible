
# Copyright: (c) 2026, Adriano J. Holanda <ajholanda@example.net>
# SPDX-License-Identifier: MIT

DOCUMENTATION = r'''
---
module: fstab

short_description: Add a fstab entry.

version_added: "1.0"

description: The M(fstab) module writes an entry to /etc/fstab file.

options:
    spec:
        description:
          - Specify the device or partition to be mounted.
        required: true
        type: str
    path:
        description:
          - Directory where the filesystem should be mounted.
        required: true
        type: str
    type:
        description:
          - Filesystem type.
        required: true
        type: str
    options:
        description:
          - Mount options.
        required: false
        default: defaults
        type: str
    dump:
        description:
          - Used by the C(dump) command to determine whether a filesystem should be backed up.
          - When the value is V(0) no dump is done.
        required: false
        default: 0
        type: int
    passno:
        description:
          - Used by the C(fsck) command to determine the order in which filesystems should be checked at boot time.
          - When the value is V(0) no check is performed.
        required: false
        default: 0
        type: int

author:
- Adriano J. Holanda (@ajholanda)
'''

EXAMPLES = r'''
- name: Add a NFS entry to fstab
  fstab:
    spec: '192.168.64.16:/home'
    path: /home
    type: nfs

- name: Create an entry for root partition
  fstab:
    spec: /dev/sda1
    path: /
    type: ext4
    dump: 1
    passno: 1

- name: Add an entry for the CD-ROM device
  fstab:
    spec: /dev/sr0
    path: /media/cdrom0
    type: 'udf,iso9660'
    options: 'user,noauto'
'''

RETURN = r'''
msg:
    description: Provide a descriptive message using some parameters.
    type: str
    returned: always
    sample: '/dev/sda1 on / type ext4 (defaults)'
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    """
    Write a mount point entry to /etc/fstab,
    preventing duplicate entries.
    """

    # Parameters
    module_args = dict(
        spec=dict(type='str', required=True),
        path=dict(type='str', required=True),
        type=dict(type='str', required=True),
        options=dict(type='str', required=False, default='defaults'),
        dump=dict(type='int', required=False, default=0),
        passno=dict(type='int', required=False, default=0)
    )

    # The result dict in the object must be filled,
    # we primarily care about changed and state
    # changed is if this module effectively modified the target
    # state will include any data that you want your module to pass back
    # for consumption, for example, in a subsequent task.
    result = dict(
        changed=False,
    )

    # The AnsibleModule object will be our abstraction working with Ansible
    # this includes instantiation, a couple of common attr would be the
    # args/params passed to the execution, as well as if the module
    # supports check mode.
    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    spec = module.params['spec']
    path = module.params['path']
    type = module.params['type']
    opts = module.params['options']
    dump = module.params['dump']
    passno = module.params['passno']

    # Build the desired entry.
    desired_fields = [
        str(spec),
        str(path),
        str(type),
        str(opts),
        str(dump),
        str(passno),
    ]

    fname = '/etc/fstab'
    if not os.path.exists(fname):
        module.fail_json(msg="%s not found" % (fname))
    if not os.access(fname, os.R_OK):
        module.fail_json(msg="%s not readable" % (fname))

    # 1. Open /etc/fstab file.
    last_line = False
    path_exists = False
    with open(fname, "r") as file:
        # 2. Read each line of the file.
        for line_number, line in enumerate(file, start=1):
            last_line = line
            text = line.strip()
    
            # 3. Ignore empty lines and comments.
            if not text or text.startswith('#'):
                continue

            # 4. Split line into fields.
            fields = text.split()
            if not 4 <= len(fields) <= 6:
                module.fail_json(
                    msg=f"invalid number of fields in {fname}, line {line_number}"
                )

            # 5. Check whether the mount point already exists.
            if fields[1] != path:
                continue

            # The fields dump and passno must be 0 when omitted.
            fields += ["0"] * (6 - len(fields))
            if fields != desired_fields:
                module.fail_json(msg=f"conflicting entry for mount point {path}")

            path_exists = True

    # 6. If the mount point does not exist, add the entry.
    if not path_exists:
        result["changed"] = True
        if not module.check_mode:
            with open(fname, "a") as file:
                if last_line and not last_line.endswith("\n"):
                    file.write("\n")
                file.write(" ".join(desired_fields) + "\n")

    result['msg'] = f'{spec} on {path} type {type} ({opts})'
    module.exit_json(**result)


if __name__ == '__main__':
    run_module()
