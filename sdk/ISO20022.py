"""
ISO20022.py

Templates (generators) for common ISO 20022 message types: pacs.008, pacs.009, camt.053.
These functions generate XML strings suitable for demo and developer flows.
They are not a complete implementation of the ISO20022 standard but provide structured templates
that can be adapted for integration testing.
"""

from typing import Dict, Optional
import xml.etree.ElementTree as ET
from xml.dom import minidom


def _pretty_xml(elem: ET.Element) -> str:
    raw = ET.tostring(elem, encoding="utf-8")
    reparsed = minidom.parseString(raw)
    return reparsed.toprettyxml(indent="  ")


def generate_pacs_008(payload: Dict[str, str]) -> str:
    """
    Payment initiation (pacs.008 - FI to FI customer credit transfer) simplified template.
    payload keys: {msg_id, creation_datetime, debtor_name, debtor_account, creditor_name, creditor_account, amount, currency}
    """
    root = ET.Element("Document")
    pmt = ET.SubElement(root, "FIToFICstmrCdtTrf")
    grp_hdr = ET.SubElement(pmt, "GrpHdr")
    ET.SubElement(grp_hdr, "MsgId").text = payload.get("msg_id", "MSG0001")
    ET.SubElement(grp_hdr, "CreDtTm").text = payload.get("creation_datetime", "")
    pstl = ET.SubElement(pmt, "CdtTrfTxInf")
    pmt_id = ET.SubElement(pstl, "PmtId")
    ET.SubElement(pmt_id, "EndToEndId").text = payload.get("msg_id", "E2E0001")

    amt = ET.SubElement(pstl, "Amt")
    instd_amt = ET.SubElement(amt, "InstdAmt", Ccy=payload.get("currency", "USD"))
    instd_amt.text = payload.get("amount", "0.00")

    dbtr = ET.SubElement(pstl, "Dbtr")
    ET.SubElement(dbtr, "Nm").text = payload.get("debtor_name", "")
    dbtr_acct = ET.SubElement(pstl, "DbtrAcct")
    ET.SubElement(dbtr_acct, "Id").text = payload.get("debtor_account", "")

    cdtr = ET.SubElement(pstl, "Cdtr")
    ET.SubElement(cdtr, "Nm").text = payload.get("creditor_name", "")
    cdtr_acct = ET.SubElement(pstl, "CdtrAcct")
    ET.SubElement(cdtr_acct, "Id").text = payload.get("creditor_account", "")

    return _pretty_xml(root)


def generate_pacs_009(payload: Dict[str, str]) -> str:
    """
    Payment cancellation or return (pacs.009) — simplified template.
    payload keys: {msg_id, original_msg_id, reason}
    """
    root = ET.Element("Document")
    pmt_rcxl = ET.SubElement(root, "FIToFIPmtCxlReq")
    ET.SubElement(pmt_rcxl, "MsgId").text = payload.get("msg_id", "MSG0001")
    ET.SubElement(pmt_rcxl, "OrgnlMsgId").text = payload.get("original_msg_id", "")
    ET.SubElement(pmt_rcxl, "Rsn").text = payload.get("reason", "")
    return _pretty_xml(root)


def generate_camt_053(payload: Dict[str, str]) -> str:
    """
    Bank statement (camt.053) — simplified template.
    payload keys: {stmt_id, acct_id, from_date, to_date, opening_balance, closing_balance}
    """
    root = ET.Element("Document")
    stmt = ET.SubElement(root, "BkToCstmrStmt")
    stmt_id = ET.SubElement(stmt, "Stmt")
    ET.SubElement(stmt_id, "Id").text = payload.get("stmt_id", "STMT0001")
    acct = ET.SubElement(stmt_id, "Acct")
    ET.SubElement(acct, "Id").text = payload.get("acct_id", "")
    bal = ET.SubElement(stmt_id, "Bal")
    ET.SubElement(bal, "FrDtTm").text = payload.get("from_date", "")
    ET.SubElement(bal, "ToDtTm").text = payload.get("to_date", "")
    ET.SubElement(bal, "OpngBal").text = payload.get("opening_balance", "0.00")
    ET.SubElement(bal, "ClsgBal").text = payload.get("closing_balance", "0.00")
    return _pretty_xml(root)