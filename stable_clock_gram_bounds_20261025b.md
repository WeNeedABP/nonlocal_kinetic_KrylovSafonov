# Random Gram bounds for the Gaussian subordination clock

Date: 2026-10-25. Author: `/root/direct_regularization`. Status: elementary auxiliary candidate, self-checked. These estimates concern only the independent subordinator clock used in TTC. They do not prove the needed two-clock occupation theorem.

## SCG1. Clock and separated-interval matrix bound

Let 0<alpha<1 and c>0. Let S be the increasing pure-jump Levy process with Levy measure c q^(-1-alpha)dq on q>0, and let S^a retain only q>=a for a>0. The full clock exists as the monotone Poisson sum because int_0^1 q q^(-1-alpha)dq<infinity. It is finite almost surely on bounded intervals; its large jumps have finite count there, though its expectation is infinite.

For physical times t>=0 and h>0 put L_r=(-r,1)^T and

    Sigma_(t,h)^a=int_(t,t+h] L_r L_r^T dS_r^a.

The superscript is omitted for the full clock. Apply the shear matrix E_t=[[1,t],[0,1]], so E_t L_r=(-(r-t),1)^T. Define

    D_h=diag(h^2,1),
    I_1=(t,t+h/4],  I_2=(t+3h/4,t+h],
    Z_j=S^a(I_j).

Then, deterministically for every nonnegative finite clock measure,

    E_t Sigma_(t,h)^a E_t^T
                  >=(1/16) min(Z_1,Z_2) D_h.        (SCG1.1)

When either Z_j is zero the inequality is trivial. Otherwise normalize the clock on each I_j to probability. For r_1 in I_1 and r_2 in I_2, the two vectors (-(r_j-t)/h,1) have Gram-sum determinant at least 1/4 and trace less than 4. Its least eigenvalue is therefore at least 1/16. Averaging the quadratic-form inequality over the two normalized clock measures proves SCG1.1, after multiplying by min(Z_1,Z_2).

For the regularized matrix

    H_(t,h)^a=E_t Sigma_(t,h)^a E_t^T+a D_h,

one consequently has

    H_(t,h)^a >=(1/16) min(a+Z_1,a+Z_2) D_h.        (SCG1.2)

The harmless regularization is essential at finite cutoff: the unregularized matrix has a positive probability of being singular.

## SCG2. Uniform negative moments, including the cutoff

For every p>0 there is C=C(alpha,c,p) such that

    E[(a+S_h^a)^(-p)]<=C h^(-p/alpha)               (SCG2.1)

for all a,h>0. For the full clock,

    E[S_h^(-p)]
      =Gamma(p/alpha)/(alpha Gamma(p))
                  [h c Gamma(1-alpha)/alpha]^(-p/alpha). (SCG2.2)

To prove SCG2.1 use z^(-p)=Gamma(p)^(-1) int_0^infinity u^(p-1)e^(-uz)du and the Poisson Laplace formula

    E e^(-u S_h^a)
       =exp[-ch int_a^infinity(1-e^(-uq))q^(-1-alpha)dq].

For u<=1/a, integrate q over [1/u,2/u] to bound the exponent's integral below by c_1 u^alpha. For u>1/a, use q in [a,2a] to obtain c_2 a^(-alpha). The negative-moment integral is therefore at most

    C int_0^(1/a) u^(p-1)e^(-c_1 h u^alpha)du
      +C e^(-c_2 h a^(-alpha))
                       int_(1/a)^infinity u^(p-1)e^(-au)du
    <=C h^(-p/alpha)
      +C a^(-p)e^(-c_2 h a^(-alpha)).

The last term is bounded by C h^(-p/alpha), since x^(p/alpha)e^(-c_2 x) is bounded on x>0. This proves SCG2.1. For a=0 the Laplace exponent is exactly c Gamma(1-alpha)u^alpha/alpha, by one integration by parts, and the same integral substitution proves SCG2.2.

No finite first moment of the clock is used in either proof.

## SCG3. Leverage and determinant moments

Combining SCG1–2, using min(z1,z2)^(-p)<=z1^(-p)+z2^(-p), gives, for every p>0,

    E[(e_v^T (H_(t,h)^a)^(-1)e_v)^p]
                          <=C h^(-p/alpha),        (SCG3.1)
    E[(det H_(t,h)^a)^(-p)]
                          <=C h^(-2p-2p/alpha).     (SCG3.2)

These hold uniformly in t,a,h. The first follows from inverse Loewner order and e_v^T D_h^(-1)e_v=1. The second follows from det H >=c min(a+Z1,a+Z2)^2 h^2, and SCG2 at exponent 2p. The quarter-interval lengths change only constants. The corresponding full-clock statements follow directly from SCG1 and SCG2.2, with e_v replaced before shearing by L_t.

For TTC the subordinator index is alpha=sigma/2. Thus the leverage moment scales as h^(-2p/sigma). The scale is an exact reflection of the stable clock and must not be replaced by the Brownian physical-time exponent h^(-p).

## SCG4. What remains unproved

These are clock-only estimates. They do not identify a full infinite-activity rough-coefficient process, establish a projected spatial density, or provide the time/scale logarithmic telescope used in the local kinetic entropy proof. In particular, conditional on a realized subordinator, its inverse physical clock has flat intervals corresponding to individual jumps. Classical kinetic transport does not run during those intervals. An argument applying a local Brownian theorem there must retain this distinction and the correct occupation measure.

Expected inverse Gram bounds are not a pathwise covariance-doubling theorem. Stable clocks can place almost all their mass before a proposed dilation endpoint, so fixed enlargement of physical time need not multiply every covariance direction by a fixed factor. A remaining closure would need a justified random-scale comparison, an averaged signed estimate, or another way to exploit the exact projected-occupation compensator identity noted in TTC's clock discussion.

