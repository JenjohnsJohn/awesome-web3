# awesome-web3

**Developer preview · MIT**

## Purpose

Build a chain-bound transaction intent without signing or broadcasting. This original, compact exercise turns the curated reading path into a reproducible invariant.

## Official reading path

- [EIP-155 replay protection](https://eips.ethereum.org/EIPS/eip-155)
- [Ethereum JSON-RPC](https://ethereum.org/developers/apis/json-rpc/)

## Reproduce

Prerequisite: Python 3.12 or later.

```sh
python -m unittest -v
```

The tests use synthetic inputs, require no credentials and make no network calls.

## Example

Run the test command, change one synthetic input in `test_app.py`, and rerun it to observe the documented invariant and rejection behavior.

## Limitations

This model produces no cryptographic signature, wallet request, RPC call, token transfer or financial transaction. It is not financial advice.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

