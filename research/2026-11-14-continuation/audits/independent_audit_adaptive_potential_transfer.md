# Independent audit of adaptive same-law potential transfer

Date: 2026-11-14 UTC. Author: /root/independent_route.
Verdict: **NCT's revised source passes in its stated future-potential
and finite-channel scope.** The simpler direct proof NCT15 is valid
and should remain the preferred proof of its maximal corollary.

## Exact version and inputs

The audited file is
`notes/adaptive_student_channels_and_maximal_future_potential_transfer.md`,
current Git blob `9b23fb066a3b466bf412bba2e0d57dbf05e37aef`.
The earlier blob `ace64aff48134a3c65c3645b391ce300491052e9` was also
read, then the revised Section 5 and exact current hash were checked.
This review binds the current hash, not just the unchanged title.

The complete NCG source
`6ab5fe9211e61239379e37d3895fc1ce0b2e60d1` was read, including the
two complementary envelopes, finite-rate shift passage, normalized
likelihood, and true postjump future potential. NGB, VSC, VSR and
SVS were already read and reconstructed in this continuation.

## 1. Finite perturbation of a bounded baseline potential

For B_m=min(B,m), the direct baseline potential
W_m(t,z)=E_Q,(t,z)int_t^H B_m is bounded and has terminal value zero.
The baseline potential process plus its accumulated work is a bounded
martingale on each finite time strip. At stopping times and after an
actual new starting state, its direct Markov-potential version gives
the needed conditional expectation. This is why the argument can
evaluate W_m at the added channel's postjump states without an
instantaneous trace theorem for B.

The added channel b_l is nonnegative and has bounded finite natural
rate. Interlacing baseline pieces at its event times, then compensating
their bounded W_m increments, gives exactly

    E^(b_l) int B_m = W_m(t,z)+E^(b_l)int L_(b_l)^g W_m.

The sign is correct. No classical derivative of W_m or a baseline
occupation density is needed. The same construction works when the
channel coefficient is predictable from the past: each stopped
baseline piece remains a martingale in the independently marked
filtration, and the receiving piece starts from its true new state.
The generator change is the full finite jump action; its usual
compensated representation includes the corresponding finite drift
compensation rather than dropping it.

Positivity of b_l permits discarding the subtractive sender term.
Since W_m<=C_BPsi, the remaining receiving term is bounded by the
actual receiving Psi. Its exact even-pair identity is NCT4:

    int a_l g'/g Psi'
      =ell_l^g Psi+(1/2)int a_l D_gPsi nu.

Here A_gPsi<=K and a_l<=sup q_s. The hypothesis of original
increment-evenness is used before the ground transform, with the
correct factor 1/2. The interior-shift supermartingale bound on Psi
and NCG4 then pay both terms uniformly. Thus the controlled work
bound is linear in C_B. Monotone convergence in m is legitimate;
the argument does not require B itself bounded.

## 2. Normalized counts and predictable channel selection

For a fixed channel, the marked likelihood multiplies its ENTIRE
even channel, not just a convenient non-even retained branch. Its
compensator is bounded by c C_ch H because
(gamma_l-1)ell_l^g<=c C_ch. The inequality
log(1+x)>=x/2 for x<=1 gives the claimed lower logarithmic jump
factor. Applying the likelihood to the controlled B-work estimate
therefore proves NCT5.

For a predictable scale schedule, restricting to kappa_s<=R gives
finite bounded designated rate. The added perturbation itself has
rate bounded independently of R and stays in the original r/2
coefficient margin. NCT3--4 apply with the varying normalization,
since multiplying by c/(1+kappa_s) bounds the receiving expression
by C(Psi+K). The constants are uniform in the schedule and R.

All truncations can be read as designations on the SAME original
marked process. Its normalized event actions increase with R.
Their expected full action is at most C_ch H, so the limit is finite
almost surely. Monotone convergence proves NCT8 without asserting
convergence of the tilted laws or making an unproved infinite-rate
change of measure. The estimate restarts after bounded stopping
times by the same actual conditional construction.

## 3. Exact Student channels and receiving chronology

The original density kappa_l r_l(w)dw has coefficient

    c_0 c_(d,sigma)
       (|w|^2/(l^2+|w|^2))^((d+sigma)/2)

relative to nu. It is nonnegative, even, and bounded uniformly in
l. Choosing c_0 below the fixed lower row reserves it as a genuine
subchannel. After the natural transform its exact rate is
kappa_l g_l/g, and its normalized receiver is K_l^g. Neither rate
nor receiver is replaced by an additive constant-rate law. Full
Student receiving tails are included.

At a designated event, its normalized weight is predictable, while
W_B is evaluated at the TRUE postjump state. Strong Markov
conditioning and Tonelli give NCT11: the future integral is counted
once for each earlier weighted event. The distinction between
strict and non-strict time order has no effect on the ordinary dt
integral. Nonnegative truncations also justify this identity if the
unweighted designated channel has infinitely many events.

The two prefactors in NCT12 have structural positive lower bounds
for 0<l<=1, including the possibility that c_0 is small but fixed.
Thus compensation yields NCT13 exactly.

## 4. The selector and the shorter maximal proof

For bounded Borel W_B, positive-scale kernel L1 continuity gives
continuity of K_l^gW_B in l at each fixed phase. Rational scales
therefore suffice. The first rational scale within epsilon of the
countable supremum is Borel. Its evaluation at the left-limit
physical state is predictable; it uses the known potential field,
not a future path value. NCT13 can thus be applied to that one
selected channel. The use of one designation avoids adding all
scale rates together.

Independently, the revised direct proof is correct and stronger:
for any 0<=H_0<=C_BPsi,

    K_l^g H_0<=C_BK_l^gPsi
       <=C_B[Psi+C l^sigma A_gPsi]
       <=C_B[Psi+C K],       0<l<=1.

The VSC centered identity, ground comparison, and A_gPsi<=K justify
every inequality. The right side is paid under the actual baseline
by supermartingality and NCG4. This proves the maximal conclusion
without adaptive counts and without requiring H_0 itself to be a
future potential. NCT's revision correctly separates this corollary
from the stronger controlled/count-weighted B-work assertions,
which still require the genuine hypothesis W_B<=C_BPsi.

## 5. Scope relevant to the dynamic-average application

If DGS supplies a nonnegative work density B_delta with baseline
future potential W_(B_delta)<=C delta Psi at EVERY starting phase,
the same factor delta survives both the controlled/count transfer
and the direct maximal receiving-potential bound. This is a valid
conditional use of NCT; an aggregate native integral alone would
not suffice.

The receiving object remains W_(B_delta). It is not B_delta at the
receiving instant. Dividing a later descendant age average by its
age still requires the displayed comparison between that age and
delta, or another paid argument. Nothing here changes the physical
kinetic law, renews the control radius, or supplies the missing
spatial communication theorem.

