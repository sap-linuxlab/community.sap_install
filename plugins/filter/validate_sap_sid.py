# SPDX-License-Identifier: Apache-2.0

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

from ansible_collections.community.sap_install.plugins.plugin_utils.sap_sid import (
    validate_sap_sid,
)

DOCUMENTATION = """
    name: validate_sap_sid
    short_description: Validate an SAP System ID and return detailed results
    description:
        - Returns detailed validation results for SAP System ID criteria.
        - Checks if it is a string, has no leading or trailing whitespace, is exactly 3 characters,
          does not start with a number, and does not contain any characters other than
          alpha characters and digits.
        - When an installer is given, the SAP System ID is also checked against the list of
          SAP System IDs reserved by that installer. The comparison is made on the uppercased
          value, so a lowercase SAP System ID is matched against the list as well.
        - A few SAP System IDs are reserved by SWPM only for a certain kind of identifier,
          database, application server stack or operating system. Such a SAP System ID stays
          reserved unless O(sid_type), O(database), O(stack) and O(platform) cover every
          restriction it carries and at least one of them falls outside its restriction. A
          restriction left unknown, by not being given or by being given a value outside the
          accepted ones, keeps the SAP System ID reserved. An empty string is not unknown,
          it states that the restriction does not apply and falls outside it. The C(hdblcm) installer reserves
          all of its SAP System IDs unconditionally, so the four have no effect there.
    options:
        _input:
            description: The value to validate
            type: any
            required: true
        installer:
            description:
                - The SAP installer whose reserved SAP System IDs are checked in addition to the
                  generic criteria.
                - When omitted, only the generic criteria are applied.
            type: str
            choices: [hdblcm, swpm]
            required: false
        sid_type:
            description:
                - Whether the value is the SAP System ID of the SAP system (V(sap)) or of the
                  database (V(db)).
            type: str
            choices: [sap, db]
            required: false
        database:
            description:
                - The database of the SAP system, named with the SAP database code.
            type: str
            choices: [ada, db2, db6, hdb, mssql, ora, syb]
            required: false
        stack:
            description:
                - The application server stack of the SAP system.
            type: str
            choices: [abap, java]
            required: false
        platform:
            description:
                - The operating system of the SAP system. V(i5) is IBM i, formerly i5/OS.
            type: str
            choices: [i5, linux, solaris, unix, windows]
            required: false
"""

EXAMPLES = """
# Execute without installer
- set_fact:
    validation: "{{ my_sid | community.sap_install.validate_sap_sid }}"

# Execute with installer 'hdblcm'
- set_fact:
    validation: "{{ my_sid | community.sap_install.validate_sap_sid('hdblcm') }}"

# Execute with installer 'swpm', DBSID and database 'ora'
- set_fact:
    validation: "{{ my_db_sid | community.sap_install.validate_sap_sid('swpm',
                                  sid_type='db', database='ora') }}"

# Use in assert with detailed error message
- assert:
    that:
      - my_sid is community.sap_install.valid_sap_sid('hdblcm')
    fail_msg: |
      Validation failed:
      {% for condition in (my_sid | community.sap_install.validate_sap_sid('hdblcm')).failed_conditions %}
      - {{ condition }}
      {% endfor %}
"""

RETURN = """
_result:
    description: Dictionary with validation results
    type: dict
    contains:
        valid:
            description: True if the SAP System ID is valid, False otherwise
            type: bool
        failed_conditions:
            description: List of failed validation conditions
            type: list
            elements: str
"""


class FilterModule(object):
    def filters(self):
        return {
            'validate_sap_sid': validate_sap_sid
        }
