# Identifier claim audit

This offline tool compares documented urn-identifier claims with Python source calls. It reads the root README and Markdown files under docs, excludes fenced code, and parses source without executing it.

## Installation and use

```sh
python3 -m pip install urn-validation-claim-audit
urn-validation-claim-audit audit .
python3 -m urn_validation_claim_audit audit . --json
```

The audit subcommand accepts a repository directory, `--verbose`, repeatable `--ignore PREFIX`, and `--fail-on high|medium` (default high). Exit status is 0 for a pass or findings below the threshold, 2 for findings at or above the threshold, and 1 for usage or I/O errors. Use `--version` for the version.

A positive claim without production evidence produces a high finding, or a medium finding when evidence exists only in tests. A negative claim contradicted by production evidence produces a high finding. The finding identifiers are:

```
documented-urn-validation-claim-false
documented-no-urn-validation-claim-false
```

Imports and aliases are resolved statically within each module. Test evidence is separate from production evidence. Files in fixtures, docs and examples do not supply production evidence. Symbol definitions and rebinding can shadow imports.

## Limitations

The recognized library predicate uses a scheme and non-empty path test; it is looser than RFC 8141 and does not enforce namespace length, the xn-- restriction, allowed characters, or component structure.

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct parse is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

An ISBN call judges a book number string and is not recognised.

An ISSN call judges a serial number string and is not recognised.

An ARK call judges an archival resource key string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so any non-empty path passes the shape check.

The scheme check is case-insensitive: URN:doi:10.1000/xyz is accepted.

A one-character namespace passes the shape check: urn:a:b is accepted.

A namespace starting with xn-- passes the shape check: urn:xn--foo:bar is accepted.

An empty namespace passes the shape check: urn::bar is accepted.

A double slash fails the shape check: urn://foo:bar is rejected.

A single space after the scheme passes the shape check.

A leading space passes the shape check.

A trailing space passes the shape check.

A trailing newline passes the shape check.

A non-ASCII character passes the shape check.

A bad percent escape passes the shape check: urn:foo:bar%zz is accepted.

A resolver address is rejected: https://nbn-resolving.org/urn:nbn:de:101 is rejected.

An empty string fails the shape check.

A conversion call never judges: to_url returns an empty string for a non-NBN URN.

Only an NBN URN resolves: to_url returns an address for urn:nbn:de:101.

A normalizing call never judges: normalize_urn returns urn:garbage for garbage input.

A detection call on a DOI URN returns handle and urn.

A detection call on an ISBN URN returns urn and isbn.

A detection call on a resolver address returns url only.

An integer input raises an error instead of judging.

A None input is rejected without judging.

A bytes input is rejected without judging.

An ISBN call accepts a URN-wrapped ISBN and is not recognised.

The predicate returns a boolean, not a match object.

The judgement is never whether a record exists.

## Differentiation

This tool does not cover fetching a URN record over the network (the record-lookup family); reading a URN out of text or a document (the extraction family); resolving a URN into a URL (the resolution family); turning a URN into a landing-page address (the conversion family); checking whether a string is a well-formed digital object identifier string (the doi family); checking whether a string is a well-formed handle-system string (the handle family); checking whether a string is a well-formed archival resource key (the ark family); checking whether a string is a well-formed preprint identifier string (the arxiv family); checking whether a string is a well-formed bare decimal integer string (the pmid family); checking whether a string is a well-formed PubMed Central ID string (the pmcid family); checking whether a string is a well-formed researcher identifier string (the orcid family); checking whether a serial number passes the ISSN check digit (the issn family); checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family); checking whether a URL is well-formed (the url family); checking whether a string is a well-formed ror string (the ror family); checking whether a string is a well-formed virtual authority file identifier string (the viaf family); checking whether a string is a well-formed wikidata identifier string (the wikidata family); checking whether a string is a well-formed integrated authority file identifier string (the gnd family); checking whether a string is a well-formed software-heritage string (the swh family); checking whether a string is a well-formed openalex identifier string (the openalex family); checking whether a string is a well-formed name identifier string (the isni family); checking whether a library identifier string is well-formed (the isil family); checking whether a string is a well-formed text-content string (the istc family); checking whether a string is a well-formed science-resource string (the cstr family); checking whether a string is a well-formed research-resource string (the rrid family); checking whether a barcode number string is well-formed (the ean family); checking whether a barcode number string is well-formed (the gtin family); checking whether a card number is well-formed (the credit-card family); checking whether an email address is well-formed (the email family); checking whether a phone number is well-formed (the phone family); checking whether a universally unique identifier string is well-formed (the uuid family); checking whether a string is a well-formed six-letter classification string (the cfi family); checking whether a creditor-reference string is well-formed (the creditor-reference family); reading a classification string out of a document (the classification-code-extraction family); looking a string up by its classification code (the classification-code-lookup family); assigning a new classification code to a string (the classification-code-assignment family); checking whether a string is a well-formed hal identifier string (the hal family).; checking whether input is checked at all (the generic validation family), checking whether a bank account number passes the IBAN check digit (the IBAN-validation family), checking whether a version string is a well-formed semantic version (the semver-validation family), checking whether a hardware address string is well-formed (the MAC-address-validation family), checking whether a business identifier code string is well-formed (the BIC-validation family), checking whether a cron-expression string is well-formed (the cron-expression-validation family), turning a cron-expression string into a human-readable sentence (the cron-expression-description family), checking whether anything runs on a schedule (the scheduled-execution family), checking whether a date string is well-formed (the date-validation family), checking whether a call times out (the timeout family), checking whether a payment is processed (the payment-processing family), reading a card number out of a document (the credit-card-extraction family), checking whether a user is authenticated (the auth family), hashing a password (the password-hashing family), generating a password (the password-generation family), encrypting a PDF (the PDF-encryption family), sending an email (the email-sending family), sending a text message (the SMS-sending family), reading data out of a document (the document-extraction family), scanning a barcode (the barcode-scanning family), checking whether a password is strong (the password-strength family), checking whether a document matches a JSON Schema (the JSON-Schema-validation family), checking whether a domain name is well-formed (the domain-validation family), checking whether an IP address is well-formed (the IP-validation family), parsing JSON (the JSON-parsing family), matching a regular expression (the regex family), parsing a URL (the URL-parsing family), fetching a URL (the URL-fetching family), resolving a domain name (the DNS family), generating a barcode (the barcode-generation family), reading an account number out of a document (the account-extraction family), reading a vehicle identification number out of a document (the VIN-extraction family), decoding a vehicle identification number (the VIN-decoding family), looking up a vehicle identification number's history (the VIN-history-lookup family), checking whether a hex color string is well-formed (the hex-color-validation family), checking whether a chemical registry number string is well-formed (the CASRN-validation family), checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family), checking whether a securities identifier string is well-formed (the ISIN-validation family), looking up a securities identifier's record (the ISIN-record-query family), reading a securities identifier out of a document (the ISIN-extraction family), checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a URN), checking whether a device identifier string is well-formed (the IMEI-validation family), checking whether a mobile equipment identifier string is well-formed (the MEID-validation family), checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family), checking whether a music number string is well-formed (the ISMN-validation family), checking whether an audiovisual number string is well-formed (the ISAN-validation family), checking whether a release identifier string is well-formed (the GRid-validation family), checking whether a serial number string is well-formed (the generic-serial-number family), checking whether a financial instrument identifier string is well-formed (the FIGI-validation family), looking up a financial instrument identifier's record (the FIGI-record-query family), reading a financial instrument identifier out of a document (the FIGI-extraction family), checking whether a recording code string is well-formed (the ISRC-validation family), checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family), checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family), checking whether a Tron address string is well-formed (the Tron-address-validation family), checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family), checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family), checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family), checking whether a transaction hash string is well-formed (the transaction-hash-validation family), checking whether a private key string is well-formed (the private-key-validation family), looking up a balance or transactions on a block explorer (the block-explorer family), generating an address (the address-generation family), reading an address out of a document (the address-extraction family), confirming receipt of a payment (the payment-receipt family), reading a spreadsheet (the spreadsheet-reading family), generating a spreadsheet (the spreadsheet-generation family), reading a Word document (the Word-reading family), generating a Word document (the Word-generation family), reading a presentation (the presentation-reading family), generating a presentation (the presentation-generation family), extracting text from a PDF (the PDF-extraction family), generating a PDF (the PDF-generation family), merging PDFs (the PDF-merging family), splitting a PDF (the PDF-splitting family), rotating a PDF (the PDF-rotation family), filling a PDF form (the PDF-form-filling family), watermarking a PDF (the PDF-watermarking family), redacting a PDF (the PDF-redaction family), compressing a PDF (the PDF-compression family), annotating a PDF (the PDF-annotation family), checking whether a container number string is well-formed (the container-number-validation family), checking whether a ship number string is well-formed (the IMO-validation family), checking whether a subscriber identity string is well-formed (the IMSI-validation family), checking whether a tax identifier string is well-formed (the VATIN-validation family), checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family), checking whether a classification string is well-formed (the classification-validation family), checking whether a six-character classification string is well-formed (the CFI-validation family).

## Matched phrases

```
validate urn
validates urn
validating urn
urn validation
urn validations
urn validator
urn validation check
urn check
check urn
verify urn
urn verification
urn is valid
urn is invalid
valid urn
invalid urn
urn validity
urn format validation
validate urn format
urn length validation
urn character validation
is valid urn
is urn valid
urn validation library
urn validation function
urn validation tool
checks urn
checking urn
verifies urn
verifying urn
validate uniform resource name
validates uniform resource name
validating uniform resource name
uniform resource name validation
uniform resource name validations
uniform resource name validator
uniform resource name validation check
uniform resource name check
check uniform resource name
verify uniform resource name
uniform resource name verification
uniform resource name is valid
uniform resource name is invalid
valid uniform resource name
invalid uniform resource name
uniform resource name validity
uniform resource name format validation
validate uniform resource name format
is valid uniform resource name
is uniform resource name valid
uniform resource name validation library
no urn validation
does not validate urn
no urn validator
no urn validation check
does not support urn validation
without urn validation
urn validation not supported
urn validation not available
cannot validate urn
cannot check urn
does not check urn
no urn check
does not verify urn
no urn verification
urn validation not implemented
does not validate urn format
no uniform resource name validation
does not validate uniform resource name
no uniform resource name validator
uniform resource name validation not supported
cannot validate uniform resource name
does not verify uniform resource name
no uniform resource name verification
uniform resource name validation not implemented
```

```
urn
uniform resource name
nbn-resolving.org
urn:
identifier
namespace
nss
scheme
```

## Phrase hazards

```
validate urn
```

The bare phrase above can describe a manual runbook step.

```
urn validation
```

The bare phrase above can describe a roadmap feature.

```
urn validator
```

The bare phrase above can describe a hosted web page.

```
urn check
```

The bare phrase above can describe a field-presence lint rule.

```
check urn
```

The bare phrase above can describe a manual runbook step.

```
verify urn
```

The bare phrase above can describe a visual account confirmation.

```
urn validation check
```

The bare phrase above can describe a field-presence check.

```
valid urn
```

The bare phrase above can appear as example output.

```
urn is valid
```

The bare phrase above can appear as example error text.

```
urn is invalid
```

The bare phrase above can name a configuration flag or column.

```
urn validity
```

The bare phrase above can describe a format without code.

```
urn format validation
```

The bare phrase above can describe a shape-only check.

```
validate urn format
```

The bare phrase above can name a specification section.

```
validate uniform resource name
```

The bare phrase above can describe a manual runbook step.

```
uniform resource name validation
```

The bare phrase above can describe a manual runbook step.

```
check uniform resource name
```

The bare phrase above can describe a manual runbook step.

```
verify uniform resource name
```

The bare phrase above can name a specification section.

```
uniform resource name check
```

The bare phrase above can name a reference-data checklist item.

```
uniform resource name validation check
```

The bare phrase above can describe a result from an external platform.

```
uniform resource name validator
```

The bare phrase above alone names a string without judging it.

```
urn
```

The bare phrase above alone does not claim a judgement.

```
uniform resource name
```

The bare phrase above alone does not claim a judgement.

```
nbn-resolving.org
```

The bare phrase above alone does not claim a judgement.

```
urn:
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
namespace
```

The bare phrase above alone does not claim a judgement.

```
nss
```

The bare phrase above alone does not claim a judgement.

```
scheme
```

The bare phrase above alone does not claim a judgement.

