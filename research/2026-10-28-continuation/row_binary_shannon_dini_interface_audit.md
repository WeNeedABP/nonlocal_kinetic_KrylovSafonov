# Independent audit of the binary Shannon Dini interface

Date: 2026-10-28. Reviewer: /root/counterprobe.
Author of the candidate: /root/row_budget.

CANDIDATE_VERSION: row_binary_shannon_dini_interface.md,
Git blob ca96985393c1a2d8a17ab3f3d6b46e28175bf24c.
The preceding version 52f6a0d21a580f788f632dc61b66a713011a3787 was read
in full; the two final clarifications on tagged logarithmic weights and
atomic support were reread at the frozen version above.

VERDICT: NO_GAP_FOUND within BSD1--6's stated auxiliary scope.
This certifies neither occupation absolute continuity nor communication
nor the unrestricted Holder target.

PROVENANCE: Read BSD and BDC completely. Reopened the full SE source at
repository commit f0facf83758920f6cf2fb3cba366c25200ba59b2, scalar_entropy.md
blob b38f928464bd6784d3904bd2f47507a0cd29cb7c, to check the exact triangular
convolution, commutator sign, auxiliary derivative, and characteristic
chain-rule mechanism. Previously read LDB/LDN and SCL2 completely and
independently reconstructed their same-time logarithmic and noise-transfer
interfaces. The reviewer supplied the elementary tilted-label edge identity
during live collaboration; this audit is independent of the author's
subsequent three-jump lower bound, killing estimate, and assembled balance.
It is not an independent discovery of that one supplied identity.

## BSA1. Assumptions used exactly

The law is actual, with predictable increment-even stable bounds; no
state-Markov coefficient or transition-density theorem for that law is used.
The tag is immutable. Killing is the actual first exit of a fixed bounded
phase box, optionally followed by deterministic terminal killing.

The assumption integral D_h dh/h dt<infinity is retained. Its use for the
sharp failure law requires the domination by SCL's W(V)-weighted law while
alive velocity is bounded. No unweighted full-velocity Dini statement is
inferred. The stable initial moment and upper bound give the exit logarithmic
moment; this is used only where BSD identifies it.

The relative first-score theorem for the SAME constant-reference triangular
kernel remains an inherited analytic input, as in BDC2. The second score is
correctly reconstructed by splitting the exponent into two halves, not by
differentiating an inequality.

## BSA2. The global polynomial reference lower bound is valid

For fixed r_1,r_2,r_3 in the three separated intervals, solving the endpoint
equations gives
    w_1=[x+r_2 v+(r_3-r_2)q]/(r_2-r_1),
    w_2=[-x-r_1 v+(r_1-r_3)q]/(r_2-r_1).
Each scalar q coefficient has magnitude bounded above and bounded away
from zero, uniformly over all three intervals. Therefore the sets violating
|w_1|>delta or |w_2|>delta are balls in q of uniformly bounded radii.
Adding the forbidden ball |q|<=delta removes uniformly bounded total volume.
A fixed sufficiently large q-ball leaves positive volume independent of
the endpoint. This is the essential uniformity check.

On the surviving q-set, |q| is bounded and the solved marks satisfy
delta<|w_i|<=C(1+|z|). The product of their two stable densities is at least
c(1+|z|)^(-2(d+sigma)); the third mark density has a fixed positive lower
bound there. The endpoint Jacobian is |r_2-r_1|^d, uniformly nondegenerate.
The shear densities and exactly-one-jump probabilities on the three
independent finite channels are bounded below by structural constants.

The remaining independent noise is a probability measure, so it has
positive mass in some fixed bounded ball. Convolution over that ball
preserves the same polynomial order. No bound on this remainder density
is required. Scaling then gives precisely BSD2.1, with
M=2(d+sigma) permissible. The logarithmic moment follows from any beta
moment below sigma. This proof is entirely for the extracted constant
reference smoother.

## BSA3. The exact edge calculation and both radial payments

Writing b=q/p and r=b+e/a, direct differentiation of p Phi(q/p) gives
    -p a D_Phi(b||b')+p e[Phi'(b')-Phi'(b)]
       =p a[D_Phi(r||b)-D_Phi(r||b')].
The equality holds algebraically for arbitrary source and receiver values;
source--receiver symmetry of a is unnecessary.

The source posterior r lies in [0,1] because the weighting coefficient
k-c is strictly positive. Binary conditioning gives
    e=b(1-b)(k_1-k_0),
so
    e^2/[a b(1-b)]<=C b(1-b).
KL<=chi-square therefore pays the large-increment adverse term by
C D_h times the rate of |w|>=h^(1/sigma), which is C D_h/h.
The retained large energy is correctly written with r at departure.
Replacing r by b in that energy would require an additional argument.

For small increments, the first and second relative scores of both colored
densities give
    |D_v^2(log q-log(p-q))|<=C h^(-2/sigma).
The coefficient covariance is even in w. Centering its linear logit
difference thus gives the second difference and a factor 1/2, exactly as
in BSD3.3. Its absolute integral is bounded by
C D_h h^(-2/sigma) integral_(|w|<h^(1/sigma)) |w|^2 nu(dw)
=C D_h/h. No derivative of the actual coefficient is taken.

For completeness, small-jump KL terms are also integrable for fixed h.
The relative first scores imply a bounded gradient of logit b, hence
|D_v b|<=C h^(-1/sigma)b(1-b). Local relative ratios over
|w|<=h^(1/sigma), followed by KL<=chi-square, bound the KL increment by
C |w|^2 h^(-2/sigma). This supplies a direct integrable majorant.

## BSA4. Actual killing information and its atoms

Alive prior centers lie in the fixed compact phase box. BSD2 gives a lower
bound on each colored smoothed density proportional to its CURRENT mass
m_i(t); the total smoothed density has the stated structural upper bound.
Dividing yields BSD4.1. Evaluating it at the actual exit observation
z+Y_h is legitimate even when the jump exit point z lies outside the box:
only the alive prior centers were required to be inside.

The entropy derivative for deleting colored mass i is
-log(p_i/p), with a nonnegative sign for the entropy lost. It is unbounded
as a branch posterior tends to zero, so BSD correctly avoids BDC's
mass-only killing bound. The log moment at the exit observation is paid by
log(1+|z+Y_h|)<=log(1+|z|)+log(1+|Y_h|).

At a physical-time atom of the exit distribution, the actual stable law
has no deterministic-time velocity jump. Thus the killed measure is a
submeasure of the pre-exit alive state measure and is supported in the
closure of the box. This also applies to an additional deterministic
terminal kill. During linear deletion at that atom all remaining prior
centers stay in the box, so BSD4.1 continues to apply at every interpolation
parameter. Jump-exit points outside the box occur in the nonatomic time
part and are already paid through their exit logarithmic moment.

For each tag, integrating -log of its decreasing remaining mass against
its removed mass, using this interpolation at atoms, is exactly
    integral_(m_i(T))^(m_i(0)) -log u du <=1.
The improper integral remains finite if a branch is exhausted. Integrating
the remaining terms over h in (0,H) gives H and H log(1/H), proving BSD1.3.
The two tags change only the harmless constant.

## BSA5. Chain rule and vanishing branches

For fixed positive h, the smoothed laws have integrable derivatives and
positive colored densities whenever the corresponding masses are positive.
The logarithmic lower bound controls logit and the entropy derivatives
at spatial infinity. The alive prior is compactly supported; the reference
noise and stable large marks have finite logarithmic moments. The centered
small-increment formula supplies the integrable local part.

One must keep the tag weights when using the factors -log m_i(t) in a
large-jump integral. Under the exact tilted formula the departure weights
are p a r for tag one and p a(1-r) for tag zero. Their space integrals are
at most C m_1(t) and C m_0(t), respectively. Therefore the time bound is
m_i(t)|log m_i(t)|, which is uniformly bounded; it is NOT total alive mass
times |log m_i(t)|. The latter could fail to be time-integrable. BSD's
stated m_i|log m_i| justification is valid with these retained weights.
The same consideration applies to colored regularizations.

These bounds justify a positive-h perspective chain rule by truncation
of the logarithmic derivatives and space cutoffs, or by positive colored
regularization followed by the given bounds. The transport integral
cancels along its measure-preserving characteristics, as in SE; no finite
first velocity moment is introduced. The remaining sink chain rule is
the continuous/atomic deletion calculation above.

## BSA6. Sign and integration of the final balance

For the auxiliary smoothing evolution,
    partial_h H_h=J_(B_h).
For the physical evolution the positive information dissipations are
J_small+J_large+J_(M_h), while the centered covariance error, large source
cost, and actual killing loss subtract. Hence
    (partial_t-partial_h)H_h
       =J_small+J_large+J_(M_h-B_h)-E_small-P_large-K_h
has the correct sign. M_h-B_h is a positive symmetric Levy generator.

Integration over [0,T] times [epsilon,H] produces terminal-time entropy,
minus initial-time entropy, minus the upper-h entropy, plus lower-h
entropy. The latter tends to zero by phase measurability of the tag:
binary Shannon uncertainty is bounded by C sqrt(D_h), and total alive
mass is at most one. The terminal boundary is at most H log 2.
Dropping the two nonpositive boundaries and using the error and killing
bounds gives exactly BSD5.2. Its right side tends to zero by Dini
integrability and H log(1/H)->0.

## BSA7. Scope conclusion

BSD establishes finite scale-integrated binary information energies and
their vanishing microscopic tail for the original unrestricted coefficient
along the specified actual stopped law. It does not estimate entropy of
the full phase occupation, remove stopping, make a macroscopic reveal
current small, or identify the large-edge tilted posterior with the
ordinary posterior. Its conclusion is compatible with the unresolved
mixed-versus-revealed boundary cancellation described in BSD6.

