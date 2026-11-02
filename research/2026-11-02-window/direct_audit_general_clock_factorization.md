# Independent audit: general reference clocks and full pressure bridges

Date: 2026-11-02. Auditor: /root/direct_contact.
Frozen source: `rank_general_clock_densities_and_source_age.md`,
`386d9853815bc88bb15283f6f843648ec6643a34` (GCD1--7; the main proof
was first read at `e986a30a563fa1841fbeb912f95e526a5ceac1e8`).

**Verdict: NO_GAP_FOUND under the explicit EOS/SCF intrinsic continuous
L2-clock scope and the separate source-overlap premise for GCD5--6.**
The pressure-clock bridge is not silently replaced by an ordinary
phase bridge.

## 1. Equal characteristic measures and pathwise density

SCF's mixed inverse-level rule defines a future kernel on a measure
equivalent to each full mean clock measure. When two continuous
intrinsic clocks A and B have the same mean phase measure, the common
kernel gives equal expectations of the future tail
`(A_r-B_r)-(A_t-B_t)` integrated against each clock. The product is
integrable by the two terminal L2 bounds. The continuous
finite-variation square identity then gives `E(A_r-B_r)^2=0`.
Rational endpoints and continuity give indistinguishability.

If nu_B=b nu_A, the state-capped clocks in GCD3 have exactly equal
characteristic measures. They remain continuous, intrinsic and L2,
with bounds B^n<=B and C^n<=nA. Applying the previous result and
increasing n proves the pathwise measure density. No boundedness of
b before capping and no dt absolute continuity are needed. The signed
version follows from the two nonnegative clocks KA+C and KA-C; the
variation domination keeps both intrinsic and L2.

## 2. Full path factorization really follows

A bounded whole-partner-path mark is integrated out first. The resulting
clock A_Phi is an intrinsic first-PHASE-segment clock and is bounded by
||Phi||A. General clock density identifies it pathwise as a Borel
state weight times dA. One can then multiply that equality by any
bounded first full marked-path functional. This order is essential:
the first history label is not made part of an intrinsic phase clock
before the equality is proved.

Disintegration consequently makes the first full-path clock bridge
independent of the entire partner path given its own phase endpoint.
For an exchange-symmetric crossing restriction, the same statement
holds at the other endpoint. Conditioning additionally on the second
phase endpoint and applying the two identities gives the product of
the two endpoint clock bridges in GCD7. The common meeting time and
position and the symmetric one-half normalization are retained.

This is stronger than future-only factorization. It still uses the
clock-sampled bridge at an off-graph or singular-pressure state. Only
the regular anchored bridge is identified with the ordinary bridge
by ECI. The fixed-gap signed tag formula is therefore a Borel velocity
difference quotient of clock conditional means, with no claimed
regularity in that velocity variable.

## 3. Source transfer, its chronology, and the positive energy

On the explicit phase-overlap set where nu_C=a beta_src, capping
1/n<=a<=n makes A^n=(1/a)C a continuous intrinsic L2 clock with mean
measure beta_src restricted to that set. It is compared to the actual
postjump-state-selected unit count N^n. The selection need not be even;
GCD does not use evenness after this restriction.

SCF's future test at the EARLIER source time s can contain the later
receiving clock integral over (s,T]. Its increments are intrinsic in
the future segment and its Borel state test is legitimate under the
stated absolute-integrability payment. Fubini then produces GCD12
with strict past source times. It does not convert a distributional
entropy derivative into a permitted test.

Taking the receiving clock to be A^n gives a nonnegative two-time
self-energy. The source-square diagonal is absent from this energy
because A^n is continuous; this does not delete the nonzero jump-square
term in SCF's separate comparison with N^n. The two assertions concern
different identities and are consistent.

For the short-age bound, A^n<=nC<=n times the full positive weighted
partner clock. The retained source is a positive subset of the genuine
all-source channel. Thus WSC/SCP bounds it by the all-source expression
without assigning the retained subset a new even compensator. Each
ordered pair of clock times at separation at most h lies in sliding
windows for at most h units of the left endpoint. This proves the
factor `2h` and the displayed h^(1+eta) estimate. The exponential-age
bound follows by the same positive Abel integration with the true
endpoint truncation.

The explicit ASP bridge example is correct: under actual postjump
source sampling, the independent mark leaves the ordinary prehistory
conditional on x and adds the deterministic 1/h label jump. A
pressure-clock bridge samples a different past and is not identified
with that source mean by future-kernel comparison.

The remaining gates are still source/pressure phase overlap, velocity
regularity of the clock conditional tag mean, the zero-gap signed
current, and the nonlinear receiving-test chain rule. None is hidden
inside the general clock uniqueness result.
