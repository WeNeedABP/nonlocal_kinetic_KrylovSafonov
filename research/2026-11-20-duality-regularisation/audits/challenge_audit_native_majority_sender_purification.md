# Independent audit of physical native-majority sender purification

Date: 20 November 2026. Auditor: `/root/native_challenge`.

Candidate: `notes/duality_calibrated_native_majority_sender_purification.md`,
exact current Git blob **75902ae8b2e1f86589aef94864a9748420ce5ddd** (NMP34).
The full initial **192b095f9f2588c29c289a1af9ce949f163ef5d2** was read;
the current source's explicit allowed sender-time interval was requested
and checked. The complete literal ZBU, SHM and SHS sources were already
read and independently reconstructed in this run.

**Verdict: NO_GAP_FOUND in the stated ordered native physical-sender and
frozen-tag original-prefix scope.**

ZBU nonnegativity gives -G0<=U<=1+G1. Consequently clipping U to [0,1]
changes its own linear height by at most the positive barrier parts.
The live-box cutoff is the declared classical error. The bound
|G_i|/alpha<=C(1+P), with the fixed higher coercive exponent, therefore
proves N1 on the actual sender carrier. Integrating with SHS gives N2.

Under the same fine observation, the binary loss identity

    E[|I-w(Y)||Y]=m+(1-2m)|w(Y)-B(Y)|

is exact on both majority branches. The observed Bayes error is already
alpha d+O(alpha), so comparison with N2 and the original-noise modulus
leaves only O(alpha) for the nonnegative excess. The SHS variance makes
the output mass of m>1/4 O(alpha); on its complement the multiplier
1-2m is at least 1/2. This proves N6 without posterior noise tails.

The physical Borel tag J0=1_{w>=1/2} satisfies both
|J0-B|<=2|w-B| and min(w,1-w)<=|w-B|. Thus N8 follows, and its
positive subpopulations 1_{J0=i}mu have full own-height occupation O(1)
by N1. Their observed Bayes error under the SAME classifier B bounds
their quadratic risk, proving N11. The original-label mismatch remains
O(alpha d), as N12 correctly states; it is not incorrectly reduced to
O(alpha). Both integrated masses and coercive localization survive.

For every permitted restart time, J0 is frozen before evolving the
common bounded original reference. Its selected F is then one fixed
original field throughout the prefix. Stopped original-source Dynkin
therefore gives N13 with the true receiving exit and uniform annular
source debt. Applying the same global pair bound at the common future
time gives N14. No derivative of J0, signed subtraction of rate measures,
or continuous earlier history for the new tags is assumed.

The revised time restriction explicitly keeps all prefix receivers in
the source-valid temporal horizon. N14 is an absolute purity statement
for new frozen labels; it is not automatically the old-label entropy
excess of OPE. Nor does the inherited time-erased spatial occupation
floor lower-bound this same-time full-phase risk. Those remain distinct
communication obligations, as stated in the candidate.
