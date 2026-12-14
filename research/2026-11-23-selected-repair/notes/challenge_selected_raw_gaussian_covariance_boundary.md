# A selected raw Gaussian covariance potential with a paid signed boundary

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **SCG37, version 2**.
Status: proved fixed-prior selected-covariance identities and budget;
independent audit requested. Physical-current identification is open.

Version 1, exact `4183fafbf6369165cba3c6f4afd1df63fd52efe0`, is
preserved in `../versions/challenge_selected_raw_gaussian_covariance_boundary_4183fafb.md`.
Its section 3 asserted an unnecessary L1-label extension with a
uniform absolute cross-gradient bound. That bound was not justified:
a conditional gradient product can put an unbounded label on the
other source's Gaussian noise. This version uses the bounded labels
already available at the declared fixed stage. The endpoint budget
and every finite-stage identity are unchanged; no L1 extension is
claimed.

## 1. Actual raw data, fixed before the auxiliary heat calculation

Read KHG37, `repair_knapsack_curvature_headroom_and_exact_raw_gain.md`,
exact `81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`; HOC37,
`repair_hinge_osgood_core_and_retained_outer_optimizer_gate.md`, exact
`cf6aa27d153c094cf6489bedb5f551953ed97780`; and their root audit
`49862a489bc5e4fa561a80753da877da69617e29`. HCC/HSL and the full
SLO/RTO sources and matching audits were read earlier in this run.
The calculation below responds to RWT37's concrete projection gate;
it does not replace the original coefficient by a relabeled one.

Fix one legal finite classical/annular/positive-age stage and one
actual KHG law. At its current marginal mu write, on the controlled
annulus E,

    A(z,w)=the ACTUAL observer-averaged raw second difference,
    d(z,w)=the sending active cap's paired height increment,
    lambda(z)>=0=the raw source multiplier,
    e(z,w)=A(z,w)-lambda(z)d(z,w),
    r(z,w)=the actual selected excess, 0<=r<=Q.        (C1)

The active cap may depend on the source. On a common cap plateau
take lambda=0, as in KHG. All observer, amplitude, or terminal
averages specified in the actual objective have already been taken
in A. Nothing in C1 is optimized again below.

The pointwise complementary-slackness rule is

    r=Q on {e>0}, r=0 on {e<0}, r in [0,Q] on {e=0}. (C2)

Equivalently r belongs to the subgradient of Q(e)_+ at e. This rule
holds for almost every source and controlled mark on the actual
occupation measure. Null-set representative choices do not affect
the posterior integrals below.

Let G(z) be KHG's gain over its strict interior comparison row.
Its exact paid resources are

    G>=kappa_h int_E |e|dm+lambda(eta+kappa_h J_i),
    G>=kappa_h int_E |A|dm, dm=nu/2.                 (C3)

The second inequality is the already established HOC O16 corollary,
not a new reserve to add to the first. It also follows from the
feasible perturbation r_0+kappa_h sign A. Every allocation below
spends a portion of this ONE actual gain.

## 2. Conditional resampling at one auxiliary Gaussian covariance

Fix a positive auxiliary covariance C. This observation is used only
to analyze the frozen fields C1. It may be independent of the RTO
observer; it does not change the physical law or its objective.
Put p_C=K_C*mu and let pi_(C,y)(dz)=K_C(y-z)mu(dz)/p_C(y).
For any integrable source label f write bar f_C(y)=E_pi f.

The posterior resampling coupling

    Pi_C(dz,dz')=int p_C(y) pi_(C,y)(dz)pi_(C,y)(dz')dy

has BOTH marginals equal to mu. For each fixed mark define

    Cov_C(r,e)
       =int r e dmu-int p_C bar r_C bar e_C dy
       =(1/2)int (r(z)-r(z'))(e(z)-e(z'))dPi_C.       (C4)

The threshold rule C2 implies that the pairwise integrand in C4 is
nonnegative, including zero ties. Consequently

    0<=Cov_C(r,e)<=Q int |e|dmu.                    (C5)

The upper bound uses |r-r'|<=Q, the triangle inequality for e-e',
and the exact two marginals. It is valid for arbitrary mu; no
Euclidean phase density, physical pair process, or history for Pi_C
is introduced.

Let P_C be the corresponding reversible Markov operator on source
labels: P_C f(z)=int K_C(y-z)bar f_C(y)dy. Then C4 equivalently says

    int r(I-P_C)e dmu>=0.                          (C6)

This is an actual selected-raw inequality. A generic measurable
bounded coefficient label need not satisfy it.

## 3. Exact signed scalar-amplitude derivative

Keep r,e,mu FIXED and replace C by s C, s>0. Write p_s,bar r_s,
bar e_s for their Gaussian convolutions. With the actual-covariance
convention, partial_s K_(sC)=(1/2)C:D^2 K_(sC). Direct differentiation
of the product perspective gives

    partial_s int p_s bar r_s bar e_s dy
              =-int p_s (grad bar r_s)^T C grad bar e_s dy,
    partial_s Cov_(sC)(r,e)
              = int p_s (grad bar r_s)^T C grad bar e_s dy. (C7)

The numerical coefficient is one, rather than two, because the
Gaussian's actual covariance is s C. At this fixed annular stage,
the raw A is bounded. KHG K12 and the strict eta give
lambda<=Q ||A||_infinity m(E)/eta; also |d|<=2H. Thus e is bounded
at this stage, although its bound need not be uniform in the later
stage, slack, or annulus limits. For a bounded label f, conditional
Cauchy--Schwarz and the own Gaussian noise give
int p_s |C^(1/2)grad bar f_s|^2<=C_d ||f||_infinity^2/s.
This justifies output cutoffs, differentiation, and the cross product
on compact positive s bands, without a phase first moment. Its
crude stage constant is used only to justify the identity; the final
endpoint budget below uses the sharp actual integral of |e|.
No extension to arbitrary unbounded L1 labels, and no uniform
absolute-gradient estimate by int |e| alone, is asserted.

Integrating C7 gives the signed identity

    int_s0^s1 int p_s (grad bar r_s)^T C grad bar e_s dy ds
            =Cov_(s1 C)(r,e)-Cov_(s0 C)(r,e).          (C8)

By C5 its absolute value is at most Q int |e|dmu. This controls the
SIGNED amplitude integral, not the integral of the absolute value
or of its positive part.

After integrating the controlled marks, C3 gives

    |int_E int_s0^s1 int p_s grad bar r_(s,w)^T
                                  C grad bar e_(s,w)dy ds dm(w)|
              <=(Q/kappa_h) int G(z)mu(dz).          (C9)

There is no annulus-mass constant in C9. At the finite stage all
integrals are literal; the full raw seminorm, rather than the
number of marks, is what pays the boundary. A sufficiently small
DECLARED multiplier in front of this exact signed cross-gradient
could therefore be absorbed into the actual optimizer gain.
No such multiplier in the complete physical current is inferred.

## 4. The height projection and a smoothed-row comparison

At the same covariance define Cov_C(r,A) by C4 with A in place of e.
Since A=e+lambda d,

    Cov_C(r,A)=Cov_C(r,e)+Cov_C(r,lambda d),
    Cov_C(r,A)>=-Q int lambda|d|dmu.                (C10)

Here lambda depends on the source, so it remains INSIDE that label
and the source integral. It cannot be pulled outside the posterior.
Integrating controlled marks bounds the adverse term by
Q int lambda J_i dmu. It is a multiple of KHG's paid dual-curvature
resource, not a new source budget with a different law.

Also |Cov_C(r,A)|<=Q int |A|dmu, by the same paired estimate without
a sign. The HOC raw-seminorm gain consequently pays both amplitude
endpoints of the analogous A cross-gradient. Its boundary-difference
bound is 2Q/kappa_h times the integrated gain, because Cov_C(r,A)
need not be nonnegative.

Reversibility of P_C makes C10 an exact same-prior row comparison:

    int r A dmu-int (P_C r) A dmu=Cov_C(r,A).        (C11)

The posterior-smoothed row a+P_C r remains in [a,a+Q], but it is
NOT asserted source-feasible and does not generate mu. C11 is only
an instantaneous identity. If lambda=0 on the entire relevant
source population, its right side is nonnegative. For nonzero
lambda the explicit cost in C10 must remain.

## 5. Conditional comonotonicity is not amplitude monotonicity

The nonnegative value in C5 need not increase with Gaussian noise.
For example, take four source atoms of masses 0.45,0.05,0.45,0.05,
with labels e respectively 1,-100,-1,100 and r=1_(e>0). Place the
first two in a close cluster and the last two in a distant close
cluster. An observation that mixes within each cluster but resolves
the two clusters has average conditional covariance tending to
9.09. An observation too noisy to distinguish either cluster has
covariance tending to the global value 5.45. Taking the within-
cluster distance small and the between-cluster distance large
realizes these limits with ordinary one-dimensional Gaussian noise.

This is an algebraic warning, not a claim that these four labels are
the raw test of a native sharp family. It proves why C5 alone does
not justify assigning a sign to C7 or applying an increasing-risk
age telescope to Cov_C(r,e). Only the signed boundary identity C8
and the endpoint budget C5 have been used above.

## 6. Exact surviving interface

Unlike an unrestricted coefficient-square potential, the selected
raw covariance has a boundary controlled by the actual optimization
gain, and its cost does not grow with a radial feature count. It
keeps the correct sending multiplier and the original μ-conditioned
posterior; no |d|μ posterior has replaced it.

To use C9 in the main proof, the COMPLETE adverse current would
have to equal, or be bounded with a controlled sign by, this signed
cross-gradient plus already paid terms. That representation is not
proved here. In particular A is frozen from the actual averaged raw
objective. Replacing it by the changing raw test of each auxiliary
covariance sC would introduce partial_s A terms and invalidate C7.
Replacing A by a conditional raw A_N before averaging would change
the optimizer and lose C2. Taking absolute values before integrating
amplitude would lose the paid boundary in C8.

Thus C4--C11 provide a concrete selected-current projection target
for the amplitude method. They neither sign the literal copy nor
close the signed gauge, and they do not establish the unrestricted
Hölder theorem.
