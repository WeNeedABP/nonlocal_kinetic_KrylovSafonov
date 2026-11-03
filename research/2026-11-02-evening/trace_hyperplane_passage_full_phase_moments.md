# A scalar passage controls the entire relative phase in every dimension

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.
This extends FPM's moment payment to a fixed spatial hyperplane in any
dimension. It does not assert simultaneous spatial meeting in d>1.

## HPM1. Projected passage and the full vector process

Let D,W take values in R^d, with D'=W, continuous D, cadlag W, no continuous
velocity martingale part or symmetric-truncation drift, and full predictable
even jump density between lambda|w|^(-d-sigma) and Lambda|w|^(-d-sigma).
Fix a unit vector e with e dot D_0>0 and put

    tau_e=inf{t>=0:e dot D_t=0},
    R_0=|D_0|^(1/(1+sigma))+|W_0|.

There are structural beta in (0,min(1,sigma)) and C<infinity such that

    E tau_e^(beta/sigma)
       +E sup_(0<=t<=tau_e)
             (|D_t|^(1/(1+sigma))+|W_t|)^beta
                                      <=C R_0^beta.          (HPM1)

The bounds are uniform in e and hold conditionally after a stopping time.
In particular, they apply to the difference of two independent actual
d-dimensional original particles, with the doubled structural bounds.

The projected scalar jump density is

    k_t^e(u)=integral_(e^perp) K_t(u e+z)dz.

It is even by the full increment symmetry and a change z->-z, and it lies
between c_(d,sigma)lambda|u|^(-1-sigma) and the corresponding upper bound.
The scalar symmetric-truncation drift stays zero: the difference between
the full radial cutoff and the scalar cutoff is integrable on the relevant
annulus/tail and is odd under w->-w. The projected continuous covariance
is zero. Thus FPM applies to (e dot D,e dot W), using its audited scalar
first-passage construction at blob
`8d8ed2e85857faf6f2289a7b5880daeb467aba7a`.

## HPM2. Sum the full-vector increments on the scalar adaptive trials

Use exactly FPM5's trial times, chosen only from the projected state:

    r_n=|e dot D_(theta_n)|^(1/(1+sigma))
                                      +|e dot W_(theta_n)|,
    theta_(n+1)=min{theta_n+h r_n^sigma,tau_e}.

After the hit put r_n=0. FPM gives some rho<1 and the same beta as above
such that

    E r_n^beta<=rho^n r_0^beta,
    E tau_e^(beta/sigma)<=C r_0^beta.               (HPM2)

The FULL-vector upper stable maximal estimate also holds conditionally:

    P(sup_(0<=s<=ell)|W_(theta+s)-W_theta|>a | F_theta)
                                      <=min{1,C ell a^(-sigma)}.

It follows from the large-vector-jump count and the compensated bounded
small-vector-jump martingale, with evenness paying the truncation drift.
Consequently, for the full trial increment maximum

    B_n=sup_(0<=s<=h r_n^sigma)|W_(theta_n+s)-W_(theta_n)|,

one has

    E[B_n^beta | F_(theta_n)]<=C r_n^beta           (HPM3)

on active trials. These full trial windows may include the remaining
part after the final hit; that only increases the upper bound.

Before the hit, telescope the vector increments over completed trials and
the current partial trial. Since beta<1,

    sup_(t<=tau_e)|W_t-W_0|^beta
                           <=sum_(active n) B_n^beta.

The possible finite accumulation of scalar trials is treated exactly as
in FPM5. Its limit is the predictable hyperplane hitting time. The full
vector velocity has no jump there, by its dt compensator, so no missing
terminal increment is discarded. Taking expectations in the preceding
bound and summing HPM2--3 gives

    E sup_(t<=tau_e)|W_t|^beta
                       <=C(|W_0|^beta+r_0^beta)<=C R_0^beta.  (HPM4)

## HPM3. Recover the complete position moment

Let H=sup_(t<=tau_e)|W_t| and k=1+sigma. Transport gives

                 sup_(t<=tau_e)|D_t|<=|D_0|+tau_e H.

Holder's inequality with exponents k/sigma and k yields

    E(tau_e H)^(beta/k)
       <=[E tau_e^(beta/sigma)]^(sigma/k)
                                    [E H^beta]^(1/k)
       <=C R_0^beta.                               (HPM5)

Together with HPM2 and HPM4 this proves HPM1. Notice that a moment of
tau_e itself is neither asserted nor used. Its small fractional moment
has precisely the exponent needed to pay the transport product.

## HPM4. A directional weighted-gauge comparison, with its exact scope

For M>=1 define a same-time anisotropic gauge

    d_(M,e)(D,W)=|W|+|P_(e^perp)D|^(1/k)+M|e dot D|^(1/k).

Suppose two original profile martingales can be realized, on every chosen
finite horizon, from starts with equal velocity and position difference
d e. Suppose the deterministic continuous profile has the global same-time
bound by d_(M,e)^alpha, with 0<alpha<beta. At the first hyperplane hit the
weighted normal-coordinate term is EXACTLY zero. HPM1 therefore gives

    E d_(M,e)(D_(tau_e),W_(tau_e))^alpha
                          <=C^(alpha/beta)d^(alpha/k).        (HPM6)

The constant is independent of M. If a finite-horizon realization is
used, append arbitrary stable noise only for the hitting estimate, as in
FPM6. The actual profile martingale is used only up to tau_e wedge T.
The escape face satisfies

    E[1_(tau_e>T)d_(M,e)(D_T,W_T)^alpha]
       <=C M^alpha d^(alpha/k)
                      (T/d^(sigma/k))^(-(beta-alpha)/sigma). (HPM7)

For each fixed M this vanishes as T tends to infinity. Optional sampling
therefore gives the conditional directional comparison

    |U(0,x+d e,v)-U(0,x,v)|
                            <=exp(C_*alpha)d^(alpha/k),       (HPM8)

under the stated realizability and global-modulus hypotheses. Different
finite-horizon laws may be used; the estimate is uniform and no infinite
martingale realization is being presumed. If the initial common velocity
is sampled from a common law, first couple that initial value and then use
conditionally independent actual futures; disintegration preserves the
individual martingale identities for almost every initial value.

This explains precisely what a scalar passage can improve in higher
dimension: one selected spatial weight disappears at its hitting face,
while all other coordinates stay controlled at the initial kinetic scale.
It does not make those other coordinates equal. If every spatial direction
is weighted by the same large M, the other weights survive that face and
HPM6 no longer gives the stated M-independent gain.

Finally, HPM8 is not a sharp-contact contradiction. Applying a large
spatial weight to DSC's gauge changes its pair transport derivative.
The resulting common-receiver deficit must be recomputed with that exact
weight and sign. Neither FPM nor HPM removes that normalization cost,
or supplies a common-velocity pure-direction anchor automatically.
