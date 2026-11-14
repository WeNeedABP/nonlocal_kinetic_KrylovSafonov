# Spatial-forcing Krylov: source scope and the exact projected current

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **PSK**, version 2.
Status: primary-source check, exact stable reduction, and explicit open
interfaces. No arbitrary-row projected Krylov estimate is asserted.

## 1. The question left open by the saved counterexamples

The narrower desired occupation bound concerns a future reward depending
only on physical time and position. One useful sufficient statement would
be, for some finite structural p and a fixed buffered geometry,

    E_(t0,x0,v0) int_(T_1)^(T_2) theta(t,X_t)dt
                             <=C ||theta||_(L^p(dt dx)), (PSK1)

uniformly over the actual original-even stable-comparable laws in the
needed class and initial phases in a fixed compact set. Stops, if used,
must retain the true original exit convention. A weaker direct comparison
of the same spatial occupation capacities under two admissible control
balls could serve the native same-reward route instead.

RLO, blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, was read in full.
Its actual singular occupations concern V and X+(T-t)V on a buffered
interval with one fixed outgoing clock T. RLO5 expressly withholds a
claim about actual X-time occupation. STO, blob
`6477dda19c893a9588353ae1c56801d02188d3b2`, was likewise read in full:
its smooth finite-shell endpoint overlap counterexample concerns
different projected controls and a focal endpoint. Neither result alone
refutes PSK1. They do prohibit importing a generic velocity/phase or
outgoing-coordinate density theorem in its place.

PTC, blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, already supplies
conditional power concentration of every scalar terminal phase
projection. OST, blob `c5797a8b33d7d6c8c57eddc1f406e256dc3e7277`, supplies
actual scalar spatial occupation integrability after time is erased,
also in fixed affine frames. These precise source results were read.
Neither supplies the arbitrary time-aligned set estimate in PSK1.

## 2. What was checked directly in the primary local proof

Hao--Zhang, *Harnack estimates for nondivergence kinetic equations*,
arXiv:2609.15534v1, Section 2.1, Lemmas 2.1--2.5 and Theorems 2.7--2.8,
was read directly on this run, including equations (2.14)--(2.24):
https://arxiv.org/html/2609.15534v1 . The saved HPR reconstruction,
blob `21d444640e21f14562faea66169944a3793e6160`, agrees with that proof.
Its local Gaussian argument uses a bounded finite matrix coefficient
potential, a covariance-order comparison, and a fine-edge absorption.
It is a continuous velocity-diffusion theorem, not a jump theorem.

The new calculation below keeps only the spatial endpoint output and
uses the exact stable reference. It therefore has a different fine face
from the full-phase theorem and different scale-comparison obligations.

## 3. Exact spatial-only stable smoothing of one actual law

Let (X_s,V_s) be an actual conservative kinetic law, X'=V, with original
even predictable row q_s(w) in [lambda,Lambda] against
nu(dw)=|w|^(-d-sigma)dw. No density or Markov hypothesis is imposed.
Fix an artificial terminal time T and write

    h=T-s,       a(kappa,h)=kappa h^(sigma+1)/(sigma+1),
    p_(s,T)^kappa(f)=E[p_a(f-X_s-hV_s)],
    Q_(s,T,w)^kappa(f)=E[q_s(w)p_a(f-X_s-hV_s)],          (PSK2)

where p_a is SVS's exact isotropic stable density. For every mark w,

    lambda p<=Q_w<=Lambda p.                            (PSK3)

The center X_s+hV_s has no kinetic drift and jumps by h w. Also
partial_s a=-kappa h^sigma. Thus, in output L1 on any positive h floor,

    partial_s p=(1/2)int delta_(h w)^2 Q_w nu(dw)
                                      -kappa h^sigma L_0 p. (PSK4)

This identity includes every physical mark and the full reference
generator. At a symmetric physical cutoff it is literal compensation.
For the limit, the first two output derivative L1 norms of p_a control
the paired-small term, and the full large-mark intensity is finite.
No derivative of q is taken. An actual immigration source would add
its literal smoothed density, with no posterior refitting.

For 0<kappa<=lambda/2 put b_w=Q_w/p-kappa. The reference scaling changes
PSK4 into the single complete forward operator

    partial_s p=(1/2)int delta_(h w)^2[p b_w]nu(dw),
    lambda/2<=b_w<=Lambda.                              (PSK5)

For gamma in (1,2), H=int p^gamma is finite at each positive floor.
The bounded derivative of the power function on the bounded density
range justifies its L1 chain rule. If p'=p(f+h w), b'=b_w(f+h w),
the exact full entropy identity is

    partial_s H=-(gamma/2)int nu(dw)int df
                     (p'b'-pb)(p'^(gamma-1)-p^(gamma-1)). (PSK6)

Equivalently, with bars denoting the average of the two endpoints,

    p'b'-pb=bar b (p'-p)+bar p (b'-b).                  (PSK7)

The first term is favorable; the second is a genuine coefficient
increment, indexed by the SAME mark whose spatial shift is h w.
This is the projected analogue to be controlled, not a matrix error
obtained by silently deleting the other physical marks.

## 4. Two separate gates in a projected coefficient-potential rectangle

At fixed physical s, T, and w, common stable convolution in kappa
does give a legitimate convex coefficient potential

    V_(s,T,w)^gamma(kappa)=int Q_w^2 p^(gamma-2)df.       (PSK8)

For 1<gamma<2 the integrand is convex in the positive denominator and
its numerator. Hence Jensen and the stable semigroup make PSK8
nonincreasing with kappa, and V_w<=Lambda^2 H. Its full nonlocal
dissipation is a nonnegative Bregman form. This much needs no matrix
representation of the original jump row.

There is no finite-dimensional label sum: w ranges over an infinite
Levy measure. Integrating the crude bound V_w<=Lambda^2 H against
nu(dw) diverges. A scale-dependent finite weight on marks is possible,
but then its age dependence and the diagonal use of shift h w in
PSK6 must both be paid. A potential derivative that controls independent
output shifts cannot simply be evaluated on this mark/output diagonal.

There is a SECOND issue even if that first current estimate is obtained.
At fixed physical s, changing h also changes the center X_s+hV_s.
After V has been hidden, increasing h is not merely further convolution
of a fixed output measure. Therefore the full-phase Gaussian covariance
ordering in the local proof does not descend automatically to PSK2.

An explicit compact-prior check isolates this issue. Fix c>1, let V
have a bounded nonzero compactly supported density on R^d, and put
X=-c h V. At age h the center is -(c-1)hV, whereas at age c h it is
zero. Stable scaling and approximate-identity convergence give

    int (p_h^kappa)^gamma ~ C_1 h^(-d(gamma-1)),
    int (p_(c h)^kappa)^gamma
                    =C_2 h^(-d(1+1/sigma)(gamma-1)).    (PSK9)

For example take V uniform on a cube to make the first asymptotic
immediate in L^gamma. The ratio tends to infinity as h decreases,
although both prior coordinates stay in one fixed compact set. Thus a
generic age-order comparison of these spatial entropies is unavailable.
This prior test is NOT an actual native counterexample. It pinpoints
the exact place where a physical-time-averaged or native structural
replacement is needed.

The saved KJN obstruction, blob
`0bc93e4f9a16932038df04ae60c83b05b8ee289b`, concerns a fine full-phase
Gaussian observation WITHOUT an extra coarse velocity output. KJC,
blob `d04166987096e25f7355897635a806a557d066f1`, pays that particular
family's telescope after adding a fixed coarse velocity observation.
KCT, blob `609b00003fa0609f5ff0fb63f698321be06d6810`, is a separate
coarse-observation countertest whose kinetic curve does not satisfy
the actual jump forward equation. All three exact files were read.
None of these distinct scopes may be silently identified with the
new spatial-only fine face. PSK9 instead addresses the projected age
comparison actually written here. This paragraph corrects a source-
scope sentence in v1; no projected-current formula or argument changed.

## 5. A positive actual projection calculation and what it suggests

PFG, `projected_first_variation_has_spatial_sobolev_gain.md`, proves an
actual finite-annulus first-variation result around a constant stable
kinetic row. Its time-integrated spatial Fourier block of frequency N
has L2 size at most C N^(-1/[2(1+sigma)]), uniformly in all coefficient
derivatives and mark cutoffs. The mechanism is directional velocity
Plancherel along the age ray, combined with exact kinetic stable damping.
All full marks remain in that calculation.

This is a concrete positive reason to keep PSK1 open: an individual
focal concentration does not remove the gain after observation time
is integrated. The nonlinear extension would have to replace PFG's
actual reference density domination by a mixed spatial/velocity norm
or an exact dual estimate on the native population. PTC's scalar power
concentration alone is not that norm, and the generic phase density
claim remains excluded by RLO.

The next executable action is to test such a mixed norm using the SAME
fixed reward and the new velocity regularization/source work, or to
prove a direct spatial-capacity comparison. Replacing an actual future
by a constant-row future, an arbitrary time-dependent decoder by a
time-erased one, or an unproved mark diagonal by a semigroup average
would leave precisely the obligations above unpaid.

The exact target remains unresolved. No new external unrestricted
stable Krylov theorem was found or imported in this focused check.
