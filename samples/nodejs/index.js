/**
 * Node.js example demonstrating:
 * - Wallet validation request formatting
 * - Transaction risk check request formatting
 * - ISO20022 (simple) generation via xmlbuilder2
 *
 * This sample uses axios and xmlbuilder2 for demonstration only.
 * It performs no authenticated calls and uses placeholder URLs.
 */

const { create } = require('xmlbuilder2');
const axios = require('axios');

// Placeholder API base
const API_BASE = (env) => `https://${env}.zkorigoapi.com/v1`;

function prepareWalletValidation(env, walletAddress, standards = { kyc: true, sanctions: true }) {
  return {
    url: `${API_BASE(env)}/wallets/validate`,
    method: 'POST',
    body: { wallet_address: walletAddress, standards }
  };
}

function prepareRiskCheck(env, transaction, sourceWallet, destinationWallet) {
  return {
    url: `${API_BASE(env)}/risk`,
    method: 'POST',
    body: {
      source_wallet: sourceWallet,
      destination_wallet: destinationWallet,
      amount: transaction.amount,
      currency: transaction.currency,
      timestamp: transaction.timestamp,
      metadata: transaction.metadata || {}
    }
  };
}

function generatePacs008(payload) {
  const root = create({ version: '1.0' })
    .ele('Document')
      .ele('FIToFICstmrCdtTrf')
        .ele('GrpHdr')
          .ele('MsgId').txt(payload.msg_id).up()
          .ele('CreDtTm').txt(payload.creation_datetime).up()
        .up()
        .ele('CdtTrfTxInf')
          .ele('PmtId')
            .ele('EndToEndId').txt(payload.msg_id).up()
          .up()
          .ele('Amt')
            .ele('InstdAmt', { Ccy: payload.currency }).txt(payload.amount).up()
          .up()
          .ele('Dbtr')
            .ele('Nm').txt(payload.debtor_name).up()
          .up()
          .ele('DbtrAcct')
            .ele('Id').txt(payload.debtor_account).up()
          .up()
          .ele('Cdtr')
            .ele('Nm').txt(payload.creditor_name).up()
          .up()
          .ele('CdtrAcct')
            .ele('Id').txt(payload.creditor_account).up()
          .up()
        .up()
      .up()
    .up();
  return root.end({ prettyPrint: true });
}

async function main() {
  const env = 'sandbox';
  const wallet = '0.0.12345';

  const validation = prepareWalletValidation(env, wallet);
  console.log("Wallet validation request (formatted):", JSON.stringify(validation, null, 2));

  const txn = { amount: '1000.00', currency: 'USD', timestamp: '2025-01-30T12:00:00Z', metadata: { purpose: 'demo' } };
  const riskReq = prepareRiskCheck(env, txn, wallet, '0.0.67890');
  console.log("Risk check request (formatted):", JSON.stringify(riskReq, null, 2));

  const iso = generatePacs008({
    msg_id: 'MSG-20250130-0001',
    creation_datetime: '2025-01-30T12:00:00Z',
    debtor_name: 'ACME Corp',
    debtor_account: 'US123456789',
    creditor_name: 'Contoso Ltd',
    creditor_account: 'GB987654321',
    amount: '1000.00',
    currency: 'USD'
  });
  console.log("Generated pacs.008 sample:\n", iso);
}

main().catch(err => console.error(err));