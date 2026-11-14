# A variable Gaussian floor: exact current and full-current countertest

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **VGF**, version 1.
Status: written auxiliary derivation and countertest; independent audit requested.
This does not refute the native signed-prefix criterion or the target theorem.

## 1. Exact additional current

Keep PRC-L/JBP's finite colored original physical population M_t, weights
g(v)=exp(-<v>^beta), h(f)=exp(-<f>^beta), 0<beta<1, and positive
smooth velocity-mask density rho. Set t=T-tau and replace the fixed
Gaussian floor by a positive C1 function epsilon(tau). Observe

    O=(F,D)=(X_t+tau V_t+epsilon(tau) Z, V_t-Y),

with the same independent standard Gaussian Z and Y of density rho.
The finite output densities are p_i=h tilde p_i, and u=p_1/(p_0+p_1).
For every compact tau interval on which epsilon is bounded away from
zero, PRC-L's L1 legality proof applies with its additional Gaussian
derivative term. Its exact reverse density equation is

    p_i' = -A_i + epsilon epsilon' h Delta_F tilde p_i - B_i.   (VGF1)

Here A_i is the COMPLETE original physical density action, and B_i is
the literal first-birth output density. No physical cutoff or receiving
tail has been removed. This follows from
partial_epsilon phi_epsilon = epsilon Delta phi_epsilon; the old
explicit ballistic derivative still cancels physical transport.

The unrestricted binary risk R=int p_0 p_1/(p_0+p_1) therefore obeys

    R' = J + N_epsilon - S,                                  (VGF2)

where J and S are precisely the current and same-posterior source loss
in PRC-L. The new current is

    N_epsilon = epsilon epsilon' [
       2 int p |grad_F u|^2
       + int p u(1-u) (Delta h)/h ].                          (VGF3)

To verify the sign and coefficient, put a=tilde p_0, b=tilde p_1,
pbar=a+b, r=ab/pbar and u=b/pbar. Direct differentiation gives

    u^2 Delta a+(1-u)^2 Delta b
        = Delta r+2 pbar |grad u|^2.

Multiply by h and integrate twice by parts. Gaussian score estimates
give integrability at each positive floor. Spatial cutoff errors vanish:
r<=pbar/4, pbar is integrable, and h and its first two derivatives are
bounded. Alternatively use the L1 heat-semigroup difference quotient
and the same bounded-gradient concavity argument as PRC-L.

The h reaction is bounded by C |epsilon epsilon'| R. The Fisher term
has a POSITIVE sign when the observation noise increases with tau.
For epsilon(tau)=c tau, c>0 fixed,

    N_epsilon = 2 c^2 tau int p |grad_F u|^2 + O(c^2 tau R).   (VGF4)

It is not a vanishing native work term. At a moving floor, PRC-G's
physical bound J<=C(1+c^(-sigma))R is valid pointwise, but VGF4 must
still be added to it.

## 2. Physical and noise directions differ

The physical output shift is A_tau w=(tau w,w). The invariant coordinate

    Q=F/tau-D

does not change under this shift. A predictor which varies in Q can
therefore have large pure-F Fisher information and little physical
increment energy. The fixed rho mask does constrain such a predictor,
but only at Q scale one, which is physical F scale tau.

This is made quantitative below for the EXACT fixed g,h and rho, with
a finite original parent of mass one and an admissible constant even
physical row. The complete large receiving form is retained.

## 3. Finite colored parent family

It suffices to work in one velocity and one spatial dimension. Fix c>0,
a>0, and use the JBP example rho(y)=c_rho exp(-sqrt(1+y^2)). Let
chi(y)=c_chi exp(-sqrt(1+y^2)) be another normalized positive density,
and chi_R(v)=R^(-1)chi(v/R), R>=1. Define

    Z_R = int g(v)^(-1) chi_R(v) dv < infinity,
    M_{tau,R}(dx,dv,di)
       = [1/(2 Z_R)] delta_{(-1)^(1-i) a tau}(dx)
                          g(v)^(-1) chi_R(v) dv,  i=0,1.     (VGF5)

This is a finite original parent of total mass one. Its g-weighted mass
is Z_R^(-1). The delta spatial sources are allowed by PRC's finite-prior
scope; they may also be replaced by narrow fixed-profile bumps at scale
tau without changing the argument. The family is a FROZEN-PRIOR test,
not an actual native common-future construction.

Take the physical row q(v,w)=q_* with any fixed q_*>0 satisfying its
structural bounds. Every physical mark is included. At epsilon=c tau,
write A=+a for color one and A=-a for color zero. Under the normalized
g-weighted prior,

    V~chi_R,  P(I=0)=P(I=1)=1/2,
    F=tau(A+V+cZ),  D=V-Y,
    Q=F/tau-D=A+Y+cZ.                                     (VGF6)

The multiplier h(F) does not change the posterior. Its expression in
(Q,D) is U_R(Q,D), with colored densities proportional to

    b_{i,R}(q,d)=int chi_R(d+y) rho(y)
                           phi_c(q-(-1)^(1-i)a-y) dy.       (VGF7)

Thus U_R=b_{1,R}/(b_{0,R}+b_{1,R}), and
u(F,D)=U_R(F/tau-D,D).

The relative first and second derivatives of chi_R satisfy
|chi_R'|<=C R^(-1)chi_R and |chi_R''|<=C R^(-2)chi_R.
Differentiate VGF7 and apply the quotient rule to obtain the GLOBAL
bounds

    |partial_D U_R|<=C/R,
    |partial_D^2 U_R|<=C/R^2,                              (VGF8)

with Q held fixed. The constants are independent of q,d,tau,R.
These estimates use derivatives of the explicit auxiliary density,
not of an arbitrary physical row.

## 4. Positive noise Fisher information survives the broad-prior limit

Let d=Rr. On compact (q,r) sets, dominated convergence in VGF7,
including its first q derivative, gives

    U_R(q,Rr) -> U_infty(q)
        = b_1(q)/(b_0(q)+b_1(q)),
    b_i(q) = (rho*phi_c)(q-(-1)^(1-i)a).                    (VGF9)

For domination, chi(r+y/R)/chi(r)<=exp(|y|/R), while the Gaussian
in VGF7 controls every fixed-q y tail. The limiting posterior is
nonconstant: otherwise the two probability densities b_0,b_1 would
coincide, forcing a nonzero translation-periodic integrable positive
density. Hence U_infty' is nonzero on some compact interval.

Along every sequence R->infinity, tau R->0, the normalized g-weighted
observation variables satisfy

    (Q,D/R,F) -> (A+Y+cZ, W,0),  W~chi independent of (A,Y,Z).

Using VGF9 on a compact interval where its derivative is nonzero gives
constants kappa_0,kappa_1>0 such that, for all sufficiently large R
and sufficiently small tau R,

    int p |grad_F u|^2 >= kappa_0/(tau^2 Z_R),
    kappa_1/Z_R <= R_risk <= 1/(4 Z_R).                    (VGF10)

The lower risk bound follows similarly from 0<U_infty<1 on a fixed
compact interval and the positive compact density. Here R_risk means
the Bayes risk, to distinguish it from the width parameter R.
h(F) is bounded below on the compact event used for both estimates.

Combining VGF4 and VGF10 gives

    N_epsilon >= kappa_2/(tau Z_R)-C tau/Z_R               (VGF11)

for a constant kappa_2>0 depending on fixed a,c,rho,chi.

## 5. The COMPLETE physical action and receiving forms remain bounded

Freeze a parent and its Y,Z samples in the physical test

    Psi(v)=g(v)h(x+tau v+c tau Z)
                  [I-U_R(x/tau+Y+cZ,v-Y)]^2.             (VGF12)

The Q argument is exactly constant under a physical velocity change.
The functions g,h have bounded derivatives through order two, and
VGF8 controls the only predictor derivatives that occur. For tau<=1,

    ||Psi||_infty+||Psi'||_infty+||Psi''||_infty <= C,

uniformly in every hidden parent and noise sample, tau and R. Therefore
the paired small jump integral and the full large jump integral give

    |L_q Psi(v)| <= C,
    |J| <= C M_{tau,R}(1)=C.                              (VGF13)

The latter is the exact combined original-generator current; it does
not integrate a divergent natural outgoing rate separately.

The retained small form is likewise bounded. In fact the physical
posterior difference is U_R(Q,D+w)-U_R(Q,D), so VGF8 and the bounded
small ground ratio give

    D_sm <= C/(R^2 Z_R).                                 (VGF14)

The COMPLETE large receiving loss is bounded by

    R_lg = int M(dz,di) int rho(dY)phi(dZ)
           int_(|w|>1) q_* g(v+w)h(F+tau w)
                  [I-u(F+tau w,D+w)]^2 nu(dw)
         <= C M(1)=C.                                   (VGF15)

Thus neither the small physical square nor the full large receiving
loss can pay the divergence in VGF11 along the sequence chosen next.

## 6. A concrete scale choice and the excluded bound

Young's inequality gives, for R>=1,

    <v>^beta <= |v|/(2R)+C R^(beta/(1-beta))+C,

and hence

    Z_R <= C exp(C R^(beta/(1-beta))).                    (VGF16)

Choose, for tau sufficiently small,

    R(tau)=[log(1/tau)]^((1-beta)/(2 beta)).                (VGF17)

Then R->infinity, tau R->0, and
tau Z_R <= C tau exp(C sqrt(log(1/tau))) -> 0.
Consequently VGF11 diverges to infinity, while VGF13--15 remain
bounded and the risk itself is bounded.

In particular there is no universal finite constant C, depending only
on the fixed structural tuple and fixed c, for either proposed bound

    J+N_epsilon <= C R_risk,

or, with any fixed finite nonnegative coefficients A,B,

    N_epsilon <= A D_sm+B R_lg+C R_risk,                   (VGF18)

over all PRC finite frozen parent measures. All tails and actual
receiving targets used in these comparisons are explicit above.

There is also a scale-sharp ratio statement. VGF10--13 imply

    liminf_(tau->0) tau (J+N_epsilon)/R_risk > 0.          (VGF19)

Indeed tau |J|/R_risk<=C tau Z_R/kappa_1->0, whereas the noise
term has a positive lower limit after the same normalization.

## 7. Scope and continuation

VGF1--4 hold on the actual common population at each positive moving
floor, with source, endpoint weights and all physical receivers kept.
VGF5--19 are an exact finite-prior countertest to generic pointwise
absorption. They do NOT supply a single actual source population with
the native fixed future reward, nor a counterexample to signed prefix
cancellation, nor a counterexample to the target Hölder estimate.

The tested Gaussian choice epsilon=c tau fixes PRC-G's physical
floor-dependent clock but introduces a genuinely critical noise cost.
A possible different route is to use a joint stable observation noise
whose tau generator is the physical diagonal A_tau. Its common-channel
cancellation must be derived before estimating any residual or ground
commutator. That separate calculation does not follow from VGF18.

Exact inherited dependencies:

- PRC-L v2, blob 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049:
  positive-floor legality and L1 Bayes-risk chain rule.
- PRC-G v2, blob cc02a2fe6fc458a1d5b5522706158a7b62f6b527:
  the fixed-floor all-mark physical clock being tested.
- JBP v1, blob 8435117a14ed78899841d99957ccb64c3d01d5e1:
  same finite weighting and ballistic observation.
- PRC v1, blob bcc24c5be9d723a0ef1df376fb913221e30739fc:
  complete original current and true receiving forms.

No external theorem beyond elementary differentiation, dominated
convergence, Taylor's formula and Young's inequality is used here.
