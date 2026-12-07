# SPDX-License-Identifier: Apache-2.0

# Constant definition of reserved SAP System IDs.

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

### SAP HANA database lifecycle manager (hdblcm)
# Reference: SAP HANA Cockpit Installation and Update Guide

# Dictionary of SIDs reserved by the hdblcm.
# The guide states no condition for any of these, beside SID.
SAP_SID_RESERVED_HDBLCM = {
    sid: {} for sid in (
        'ADD', 'ALL', 'AMD', 'AND', 'ANY', 'ARE', 'ASC', 'AUX', 'AVG', 'BIT',
        'CDC', 'COM', 'CON', 'DBA', 'END', 'EPS', 'FOR', 'GET', 'GID', 'IBM',
        'INT', 'KEY', 'LOG', 'LPT', 'MAP', 'MAX', 'MIN', 'MON', 'NIX', 'NOT',
        'NUL', 'OFF', 'OLD', 'OMS', 'OUT', 'PAD', 'PRN', 'RAW', 'REF', 'ROW',
        'SAP', 'SET', 'SGA', 'SHG', 'SID', 'SQL', 'SUM', 'SYS', 'TMP', 'TOP',
        'UID', 'USE', 'USR', 'VAR',
    )
}

### Software Provisioning Manager (SWPM)
# Reference: SAP Note 1979280 version 24 (2026/01/08)

# SWPM installer accepts additional arguments for conditional reservations.
# These arguments should be set based on parsed Product Catalog ID.
# - sid_type: The type of SAP System ID.
# - database: The type of database.
# - stack: The type of SAP stack.
# - platform: The operating system.

# Allowed values for additional arguments, used for conditional SIDs.
# SID types are based on 'SAPSID' and 'DBSID' as mentioned in the note.
SAP_SID_TYPES = ['sap', 'db']
# Databases are short identifiers for the respective database types.
SAP_SID_DATABASES = ['ada', 'db2', 'db6', 'hdb', 'mssql', 'ora', 'syb']
# Stacks are based on 'SAP application server ABAP or Java' as mentioned in the note.
SAP_SID_STACKS = ['abap', 'java']
# Platforms are based on the 'Restricted Platforms' column in the note.
# RHEL and SLES are 'linux', but others are maintained as listed in the note.
SAP_SID_PLATFORMS = ['i5', 'linux', 'solaris', 'unix', 'windows']

# List of SIDs unconditionally reserved by the SWPM.
# Only SIDs with no specific conditions are listed here.
# Present in SAP Note with 'All' Restricted Platforms and no conditions.
#
# Unconditional regardless of SAP Note:
# - LOG is important keyword, note restricts it to i5 & Windows.
# - VAR is important keyword, note restricts it to i5 & Windows.
_SWPM_UNCONDITIONAL = (
    'ADD', 'ALL', 'AMD', 'AND', 'ANY', 'ASC', 'BIT', 'DAA', 'DBA', 'END',
    'EPS', 'FOR', 'GET', 'GID', 'IBM', 'INT', 'KEY', 'LOG', 'MAP', 'MAX',
    'MIN', 'MON', 'NIX', 'NOT', 'OFF', 'OLD', 'OMS', 'OUT', 'RAW', 'REF',
    'ROW', 'SAP', 'SET', 'SGA', 'SHG', 'SID', 'SQL', 'SUM', 'SYS', 'TMP',
    'UID', 'VAR',
)

# Dictionary of SIDs conditionally reserved by the SWPM.
# Rules:
# - sid_types is used only if SAPSID or DBSID is mentioned, not both together.
# - databases is used only if specific database is specified.
# - platforms is used only if Restricted Platforms mentions specific platforms
#             and not if it is 'All'.
# - stacks is used only if specific stack is mentioned, not both together or none.
_SWPM_CONDITIONAL = {
    # SAPSID or DBSID
    'ADM': {'sid_types': ('sap',)},
    'ARE': {'sid_types': ('sap',)},
    'AVG': {'sid_types': ('sap',)},
    'USR': {'sid_types': ('db',)},
    # SAP application server stack
    'ECO': {'stacks': ('abap',)},
    # Microsoft SQL Server
    'CDC': {'databases': ('mssql',)},
    'DBO': {'databases': ('mssql',)},
    'PAD': {'databases': ('mssql',)},
    'TOP': {'databases': ('mssql',)},
    'USE': {'databases': ('mssql',)},
    # Db2
    # Note restricts it to Unix & Windows, where Unix covers Linux as well.
    # Both SAP codes for Db2 are accepted, as either can appear in a product ID.
    'DBM': {'sid_types': ('db',), 'databases': ('db6', 'db2'),
            'platforms': ('linux', 'unix', 'windows')},
    # Solaris
    'NET': {'platforms': ('solaris',)},
    # Windows
    'AUX': {'platforms': ('windows',)},
    'COM': {'platforms': ('windows',)},
    'CON': {'platforms': ('windows',)},
    'LPT': {'platforms': ('windows',)},
    'NUL': {'platforms': ('windows',)},
    'PRN': {'platforms': ('windows',)},
    # Windows and i5
    'BIN': {'platforms': ('i5', 'windows'), 'stacks': ('abap',)},
    'DTD': {'platforms': ('i5', 'windows'), 'stacks': ('java',)},
    'EXE': {'platforms': ('i5', 'windows')},
    'LIB': {'platforms': ('i5', 'windows'), 'stacks': ('java',)},
    'MEM': {'platforms': ('i5', 'windows'), 'stacks': ('abap',)},
    'MIG': {'platforms': ('i5', 'windows'), 'stacks': ('abap',)},
    'TRC': {'platforms': ('i5', 'windows')},
}

# Convert unconditional list into dictionary and combine with conditional.
SAP_SID_RESERVED_SWPM = dict({sid: {} for sid in _SWPM_UNCONDITIONAL}, **_SWPM_CONDITIONAL)
