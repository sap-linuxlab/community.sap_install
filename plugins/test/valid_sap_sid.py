# SPDX-License-Identifier: Apache-2.0

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

from ansible_collections.community.sap_install.plugins.plugin_utils.sap_sid import (
    validate_sap_sid,
)

DOCUMENTATION = """
    name: valid_sap_sid
    short_description: Test if a string is a valid SAP System ID
    description:
        - Tests if a string meets SAP System ID validation criteria.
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
          accepted ones, keeps the SAP System ID reserved. The C(hdblcm) installer reserves
          all of its SAP System IDs unconditionally, so the four have no effect there.
        - Use the P(community.sap_install.validate_sap_sid#filter) filter to report why a value failed.
    options:
        _input:
            description: The string to test
            type: string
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
- assert:
    that:
      - my_sid is community.sap_install.valid_sap_sid
    fail_msg: "{{ my_sid }} is not a valid SAP System ID"

# Execute with installer 'hdblcm'
- assert:
    that:
      - my_sid is community.sap_install.valid_sap_sid('hdblcm')
    fail_msg: "{{ my_sid }} is not a valid SAP System ID for hdblcm"

# Execute with installer 'swpm', DBSID and database 'ora'
- assert:
    that:
      - my_db_sid is community.sap_install.valid_sap_sid('swpm', sid_type='db', database='ora')
    fail_msg: "{{ my_db_sid }} is not a valid database SAP System ID for swpm"

# In a conditional
- debug:
    msg: "Valid SAP System ID"
  when: my_sid is community.sap_install.valid_sap_sid
"""

RETURN = """
_result:
    description: True if the string meets all SAP System ID criteria, False otherwise
    type: bool
"""


def valid_sap_sid(value, installer=None, sid_type=None, database=None, stack=None, platform=None):
    """
    Test if value is a valid SAP System ID.

    Shares its criteria with the 'validate_sap_sid' filter, which reports
    which of them failed.

    Returns True if valid, False if invalid
    """
    return validate_sap_sid(value, installer, sid_type, database, stack, platform)['valid']


class TestModule(object):
    def tests(self):
        return {
            'valid_sap_sid': valid_sap_sid,
        }
