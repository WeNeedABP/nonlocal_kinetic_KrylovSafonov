# Reconstruction audit of the full signed hierarchical passive obstruction

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Frozen candidate:
full_signed_hierarchical_passive_obstruction_20261027a.md,
6c42c4cf3b67eec25bb20a486af03052bc43fa5e.

Verdict: NO_GAP_FOUND in FSH1--FSH6. This is a frozen-prior,
q-dependent Gaussian-mixture obstruction to a uniform upper bound
for the full signed passive first variation. It is not an actual
kinetic PDE construction and does not settle the target.

## A. Provenance and source scope

I read the whole candidate and the complete MPF, FHP and BFR inputs
at the frozen hashes listed in FSH. I also read the complete
canonical_full_horizon_obstruction_audit_20261026b.md
(8385b125ed6d28c1358726f2623b8af902fa5c21) to check the representation
distinction.

The author proposed the finite-pair domination and hierarchy-gap
argument. Before the candidate was written, I independently checked
that algebra and discussed the normalized small/large-current-size
domination with the author. This is a separate full reconstruction
of a jointly discussed proof, not independent discovery of its
main idea and not a blinded audit.

## B. Exact additive sign and pair domination

Conditioning on the original observation and independent additive
jump gives E[F|O,J]=m(O). Expanding the perspective first variation
therefore yields exactly -E|m(O+J)-m(O)|^2. The pre-posterior is
used at both arguments; substituting the post-posterior would change
the quantity.

For probability vectors p_i,q_i,
p_i-q_i=sum_j(p_iq_j-p_jq_i). Antisymmetrizing the color sum
over i<j produces the displayed pair identity. Cauchy--Schwarz with
weights p_i+p_j has total weight M-1, and q_i+q_j<=1 removes the
remaining square factor. Multiplication by the observation density
gives precisely the pair's unnormalized Gaussian mixture density.
There is no missing factor two or change of pair prior.

Applying BFR to these additive pair energies proves integrability
for each finite spatial prior. The potentially enormous finite-M
factor is used only while N is already fixed; it is not presented
as a structural general-prior constant.

## C. Scale-gap tightness and ordered limits

For a pair first differing at digit n, half its spatial distance is
r^n(1+O(r)), uniformly over the fixed finite list. Thus BFR's
full-q bound has its unique scale near h_n=r^(n/gamma).
Outside the union of all hierarchy windows, every pair is outside
its own window. Integrating the two power tails gives exactly the
R^(-gamma sigma) decay claimed in FSH4.4, with C_N allowed to
depend arbitrarily on the fixed N.

This is sufficient for the ordered argument:
fix N and R; take r to zero so the windows are disjoint and the
isolated-prefix limit applies; then take R to infinity. No
uniform-in-N interchange is used.

On one normalized window, h=h_n u and q=q_n k satisfy
h_n q_n^(-alpha)=1, so the measure is
c_alpha du k^(-1-alpha)dk. For fixed u,k and positive copied
covariance, the remote prefix likelihoods tend to zero at both
the pre- and post-observations. A common additive channel does
not disclose the hidden finer digits. Bounded posteriors justify
the pointwise expectation limit.

The uniform bound C min(1,k u^(-1/alpha)) is integrable against
k^(-1-alpha)dk at both ends on a compact positive u interval.
It therefore justifies integrating every current size before
removing the copied-horizon window. This is the step that was
absent from the earlier selected-band-only conclusion.

## D. Exact label normalization

Given a prefix through n-1, the conditional terminal color at the
nth scale is
1/2+L_(n-1)+delta_N A_n b_n.
A_n is constant on that prefix. On A_n=0 the limiting posterior is
constant; on A_n=1 its difference is delta_N times the posterior
difference for binary labels -1,1. Therefore the energy coefficient
is delta_N^2 P(A_n=1), using B_* defined for labels -1,1.

At the last scale the coefficient is epsilon^2 for the remaining
sign H. There is no extra factor four: it is already contained in
the definition of B_*. The exact baseline limit is consequently
B_*[delta_N^2 sum_n P(A_n=1)+epsilon^2], bounded by
B_*(kappa^2+epsilon^2).

## E. Full signed comparison and absolute existence

On the selected q bands, FHP gives the full-h positive lower bound
c sqrt(N)-C. Outside their union, the maps are exactly common
additive maps, so the omitted contribution is nonpositive and
its magnitude is at most the complete baseline budget just bounded.

For each fixed N both limiting requirements can be met by one
sufficiently small r_N. This choice does not need to be uniform
in N. The resulting full signed lower bound follows directly.

The integral is not defined by conditionally convergent subtraction.
Outside the selected bands its absolute value is bounded by the
finite baseline. On each selected band,
integral_h E|T_q| dh<=C q^alpha; integrating q over [q_n,2q_n]
costs a fixed multiple of log 2. There are finitely many bands
for every N. Hence each full integral is absolutely convergent.

## F. Exact mathematical limitation

MPF6's Gaussian mixture gives genuine increment-even stable-comparable
kernels with constants independent of the hierarchy. However, the
passive channel representation used here depends on q.
CTM's one canonical q-independent tail map has nonadditive omitted
current sizes, whose sign is not covered by FSH2. The candidate
correctly makes no full-signed CTM conclusion.

The priors are frozen finite atomic populations; the theorem supplies
no controlled-source classical solution over a fixed physical time,
no exit-record estimate, and no CSO pair of near-extremal fibres.
The new result invalidates a prior-uniform full-signed bound in
the explicit representation class, while those actual-evolution
obligations remain separate.

