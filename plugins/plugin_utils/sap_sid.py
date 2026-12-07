# SPDX-License-Identifier: Apache-2.0

# Shared plugin_utils for SAP System ID validation.

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

from ansible_collections.community.sap_install.plugins.plugin_utils.sap_installers import (
    HDBLCM,
    SWPM,
    assert_known_installer,
)
from ansible_collections.community.sap_install.plugins.plugin_utils.sap_sid_reserved import (
    SAP_SID_DATABASES,
    SAP_SID_PLATFORMS,
    SAP_SID_RESERVED_HDBLCM,
    SAP_SID_RESERVED_SWPM,
    SAP_SID_STACKS,
    SAP_SID_TYPES,
)

SAP_SID_RESERVED = {
    HDBLCM: SAP_SID_RESERVED_HDBLCM,
    SWPM: SAP_SID_RESERVED_SWPM,
}


def _is_valid_item(value, accepted):
    """
    Return the value lowercased, or None when it is not a valid value in the accepted list.

    An empty string is a supplied context with no value, so it is returned as it is and
    falls outside every restriction. None stays reserved for an unknown context.
    """
    if isinstance(value, str):
        value = value.strip().lower()
        if value == '' or value in accepted:
            return value
    return None


def _is_reserved(restrictions, context):
    """
    Report whether a reserved SAP System ID applies in the given context.

    The SAP System ID stays reserved unless the caller supplied the context of
    every restriction it carries and at least one of those values falls outside
    its restriction. No restrictions at all means the SAP System ID is always
    reserved.
    """
    matched = True
    for restriction, accepted in restrictions.items():
        supplied = context.get(restriction)
        if supplied is None:
            # Without this context the SAP System ID stays reserved, whatever
            # the other restrictions say.
            return True
        if supplied not in accepted:
            matched = False
    return matched


def _reserved_condition(installer, sid, restrictions):
    """Describe a reserved SAP System ID and the restrictions it is reserved under."""
    clauses = []
    if 'sid_types' in restrictions:
        clauses.append("as a %s" % " or ".join(t.upper() + 'SID' for t in restrictions['sid_types']))
    if 'databases' in restrictions:
        clauses.append("for %s" % " or ".join(d.upper() for d in restrictions['databases']))
    if 'stacks' in restrictions:
        clauses.append("for %s application servers" % " or ".join(s.upper() for s in restrictions['stacks']))
    if 'platforms' in restrictions:
        clauses.append("on %s" % " or ".join(p.upper() for p in restrictions['platforms']))

    return "Must not be a SAP System ID reserved by %s, but '%s' is reserved%s!" % (
        installer, sid, (' ' + ', '.join(clauses)) if clauses else ''
    )


def validate_sap_sid(value, installer=None, sid_type=None, database=None, stack=None, platform=None):
    """
    Validate an SAP System ID and return detailed failure information.

    Installer independent criteria, always applied:
    1. Must be a string
    2. Must not have leading or trailing whitespace
    3. Must be exactly 3 characters
    4. Must not start with a digit
    5. Must consist of alpha characters and digits only
    6. Must not be a reserved SAP System ID for the given installer and context

    A few SAP System IDs are reserved by SWPM only for a certain kind of
    identifier, database, application server stack or operating system.
    Such a SAP System ID stays reserved unless sid_type, database, stack and
    platform cover every restriction it carries and at least one of them falls
    outside its restriction. A restriction left unknown, by not being given or
    by being given a value outside the accepted ones, keeps it reserved.
    An empty string is not unknown: it states that the restriction does not
    apply, so it falls outside the restriction.

    Returns a dict consisting of a 'valid' boolean and a list of
    'failed_conditions'.
    """
    assert_known_installer(installer)

    result = {
        'valid': True,
        'failed_conditions': []
    }

    if not isinstance(value, str):
        result['valid'] = False
        result['failed_conditions'].append(
            f"Must be a string, got {type(value).__name__} '{value}'!"
        )
        return result

    # Convert to regular string to handle AnsibleUnsafeText
    str_value = str(value)

    # Leading or trailing whitespace
    if str_value != str_value.strip():
        result['valid'] = False
        result['failed_conditions'].append(
            f"Must not have leading or trailing whitespace, got '{str_value}'!"
        )

    stripped = str_value.strip()

    # Wrong length
    if len(stripped) != 3:
        result['valid'] = False
        result['failed_conditions'].append(
            f"Length must be exactly 3 characters, got {len(stripped)}!"
        )

    # Starts with a digit
    if stripped and stripped[0].isdigit():
        result['valid'] = False
        result['failed_conditions'].append(
            f"Must not start with a number, starts with '{stripped[0]}'!"
        )

    # Contains characters other than alpha characters and digits
    if stripped and not stripped.isalnum():
        result['valid'] = False
        result['failed_conditions'].append(
            "Must not contain any characters other than alpha characters or digits!"
        )

    # Reserved by the installer, unless the caller's context rules it out
    if installer is not None:
        reserved_sids = SAP_SID_RESERVED[installer]
        restrictions = reserved_sids.get(stripped.upper())
        context = {
            'sid_types': _is_valid_item(sid_type, SAP_SID_TYPES),
            'databases': _is_valid_item(database, SAP_SID_DATABASES),
            'stacks': _is_valid_item(stack, SAP_SID_STACKS),
            'platforms': _is_valid_item(platform, SAP_SID_PLATFORMS),
        }
        if restrictions is not None and _is_reserved(restrictions, context):
            result['valid'] = False
            result['failed_conditions'].append(
                _reserved_condition(installer, stripped, restrictions)
            )

    return result
