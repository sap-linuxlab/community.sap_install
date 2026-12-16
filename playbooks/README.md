
# Ansible Collection Playbooks

The playbooks in this directory are samples of how to use the roles of this collection.<br>
Each `sample-` playbook shows one role or scenario with the mandatory variables only, so copy it and adapt it for your own playbooks.<br>
The header of every sample lists its prerequisites and refers to the README of the role for all available variables.

> **NOTE: For complete end-to-end deployments of SAP systems, use [ansible.playbooks_for_sap](https://github.com/sap-linuxlab/ansible.playbooks_for_sap) (AP4S).**<br>
> It is the collection of ready-to-use playbooks, which combine the roles of this collection into full scenarios.<br>
> The samples here intentionally cover a single role each.

## Samples

All host groups, hostnames, addresses and passwords are placeholders.<br>
Passwords in the samples are examples only, do not use them. Protect real credentials, e.g. with `ansible-vault`.

| Area | Sample | Shows |
| --- | --- | --- |
| Preconfigure | `sample-sap-general-preconfigure.yml` | Role `sap_general_preconfigure` |
| Preconfigure | `sample-sap-hana-preconfigure.yml` | Roles `sap_general_preconfigure` and `sap_hana_preconfigure` |
| Preconfigure | `sample-sap-netweaver-preconfigure.yml` | Roles `sap_general_preconfigure` and `sap_netweaver_preconfigure` |
| Storage | `sample-sap-storage-setup.yml` | Role `sap_storage_setup` with multipath, striped and plain block disks, swap disk, swap file and NFS mount |
| Installation media | `sample-sap-install-media-detect.yml` | Role `sap_install_media_detect` for SAP HANA, ASCS and PAS hosts |
| SAP HANA | `sample-sap-hana-install-scaleup.yml` | Role `sap_hana_install`, scale-up system |
| SAP HANA | `sample-sap-hana-install-scaleout.yml` | Role `sap_hana_install`, scale-out system |
| SAP SWPM | `sample-sap-swpm-role-variables.yml` | Role `sap_swpm` with role variables, installation or restore |
| SAP SWPM | `sample-sap-swpm-templates.yml` | Role `sap_swpm` with `sap_swpm_templates_install_dictionary` |
| SAP SWPM | `sample-sap-swpm-existing-inifile.yml` | Role `sap_swpm` with an existing `inifile.params` |
| High Availability | `sample-sap-ha-pacemaker-cluster-hana-scale-up.yml` | Role `sap_ha_pacemaker_cluster`, SAP HANA scale-up cluster |
| High Availability | `sample-sap-ha-pacemaker-cluster-ascs-ers.yml` | Role `sap_ha_pacemaker_cluster`, SAP NetWeaver ASCS and ERS cluster |

The directory `vars` contains the variable files used by the SWPM samples, because their variable sets are too long to read inline.

For SAP HANA System Replication, see the example in the README of the role `sap_ha_install_hana_hsr`.

### Usage

Copy a sample and adapt the host groups and variables for your environment. Then run it against your inventory:

```bash
ansible-playbook -i my_inventory sample-sap-hana-install-scaleup.yml
```

When running against remote hosts, the connection user needs to be able to become root.<br>
Pass `-u <user>` for the SSH user, `-k` to ask for the SSH password and `-K` to ask for the privilege escalation password, if they are required.

> **NOTE:** Use `--check` first with the sample `sample-sap-storage-setup.yml`, to review changes before disks are configured.


## Ready to use playbooks

The following playbooks are ready to use directly with `ansible-playbook` command.
| Area | Sample | Shows |
| --- | --- | --- |
| Preconfigure | `sap_hana_preconfigure_exec.yml` | Roles `sap_general_preconfigure` and `sap_hana_preconfigure` |

### Usage example for `sap_hana_preconfigure_exec`

1. Prepare your Ansible inventory file. Example of file `my_inventory`:
```yaml
[hana_hosts]
hana1
hana2
```

> **NOTE:** Ensure that the hosts defined in your inventory are accessible via SSH or define the appropriate connection parameters in your inventory file.

2. Prepare the variable file. Example of file `my_vars.yml`:
```yaml
---
# Control variables for playbook execution
sap_playbook_parameter_confirm: false  # Set to true, if playbooks should wait for confirmation before execution.

# Variables for Ansible Role 'sap_general_preconfigure'
sap_general_preconfigure_domain: 'example.com'
sap_general_preconfigure_modify_etc_hosts: true
sap_general_preconfigure_update: true
sap_general_preconfigure_reboot_ok: false

# Variables for Ansible Role 'sap_hana_preconfigure'
sap_hana_preconfigure_update: true
sap_hana_preconfigure_reboot_ok: true
```
> **(RedHat specific) NOTE:** RHEL OS generally comes with SElinux enabled in 'enforcing' mode by default.<br>
> Executing this role with default mode set to `permissive` will attempt to lower the SElinux mode to `permissive`.<br>
> This will fail if the default value of `sap_general_preconfigure_fail_if_selinux_mode_lowered` is not set to `false`,
> or the SElinux mode is not already set to `permissive`.<br>
> Add following variables to your variable file if you want to control the SELinux behavior:
> ```yaml
> sap_general_preconfigure_selinux_mode: 'enforcing'
> # sap_general_preconfigure_fail_if_selinux_mode_lowered: false
> ```

> **NOTE:** See the README of the roles `sap_general_preconfigure` and `sap_hana_preconfigure` for detailed information on the variables and their usage.

3. Run the playbook with your inventory and variable file:
```bash
ansible-playbook community.sap_install.sap_hana_preconfigure_exec.yml -i my_inventory -e @my_vars.yml -e sap_hana_group=hana_hosts
```

> **NOTE:** The variable `sap_hana_group` should match the host group defined in your inventory file for the HANA hosts.

Optionally you can run the playbook inside of another using `import_playbook`:
```yaml
---
- name: Run SAP HANA preconfigure playbook
  import_playbook: community.sap_install.sap_hana_preconfigure_exec.yml
  vars:
    sap_hana_group: hana_hosts
  vars_files:
    - my_vars.yml
```


## Plugin tests

The playbooks starting with `test-` test the plugins of this collection and are not samples for users.

> **NOTE:** Playbooks with a hyphen in the file name cannot be called directly by `ansible-playbook` using the collection name.<br>
> That is why all playbooks in this directory are meant to be copied or run by their file path.

