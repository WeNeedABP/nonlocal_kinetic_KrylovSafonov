# An exact small-channel absolute-power potential after Gaussian observation

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved frozen-channel potential and matched-age physical inequality.
The complement, changing cutoff, and rational transport current remain
unpaid. This is not an occupation theorem.

Sources read: HPR `age_hao_zhang_primary_rectangle_reconstruction.md`, PMP
`clock_exact_positive_matrix_potential.md`, PCH
`age_power_coefficient_heat_potentials.md`, and GMS/RDG in the
`2026-10-30-second-window` directory. HZS in `2026-10-30-window` records
the separate Gaussian-symbol and diagonal-mark obstructions.

## NSP1. A Gaussian interpolation inequality for every prior

Use the convention `hat g_S(xi)=exp(-xi^T S xi)` in phase dimension `D`.
Fix `1<gamma<2`. If `S>0` and `0<=Q<=S/4`, then

    g_(S+Q)>=c_D g_S,
    g_(S+Q)<=C_(D,gamma) g_S^(1-gamma/2) g_(2S)^(gamma/2). (NSP1)

For the lower bound use `(S+Q)^(-1)<=S^(-1)` and
`det(S+Q)<= (5/4)^D det S`. For the upper bound,

    (S+Q)^(-1)>=(4/5)S^(-1)
       >=[(1-gamma/2)+(gamma/2)/2]S^(-1),

since the last scalar is `1-gamma/4<=3/4`. The Gaussian normalization
cost can be taken as `2^(D gamma/4)`, uniformly bounded as `gamma` tends
to one. The same inequalities hold for any probability mixture `K` of
the kernels `g_(S+Q)` with `0<=Q<=S/4`.

For any finite positive prior `mu`, set `f=mu*g_S`, `f_2=mu*g_(2S)`,
and `h=mu*K`. Holder's inequality under the same measure `mu` gives

    c_D f<=h<=C f^(1-gamma/2) f_2^(gamma/2),
    h^2 f^(gamma-2)<=C^2 f_2^gamma.                (NSP2)

No density, moment, or probability normalization of `mu` is needed.
In particular,

    integral h^2/f^(2-gamma)
        <=C integral f_2^gamma<=C integral f^gamma. (NSP3)

The last step is ordinary Gaussian convolution contraction in L^gamma.
The posterior ratio `h/f` may be unbounded pointwise; that does not
invalidate the integrated absolute-power estimate.

## NSP2. Application to the exact positive PMP flux

At a fixed physical source time freeze a linear jump direction
`L:R^d->R^D`. Let `mu` be the actual prior, with its actual departure
rows retained, under PMP's full-row lower and upper hypotheses. PMP
supplies the positive matrix kernel `N_(k,R)` and
common scalar kernel `J_R`, with mass `Z_R=c_sigma R^(2-sigma)`, such that

    lambda ell J_R I<=N_(k,R)<=Lambda L_* J_R I.

The scalar probability `Psi_R=J_R/Z_R` is a mixture of velocity Gaussians
of actual covariance `u Q I`, `0<u<1`, `0<Q<=R^2`. Embed those increments
along `L`. After convolution by `g_S`, their added covariance parameter
is `(u Q/2) L L^T`. Thus NSP1 applies whenever

    (R^2/2) L L^T <= S/4.                         (NSP4)

Let `mathcal Q_R` be the matrix receiving measure obtained by applying
the actual `N_(k,R)` at each departure point, and set

    q_R=mathcal Q_R*g_S,       f=mu*g_S,
    B_R=q_R/(Z_R f).

The scalar comparison and NSP2 give

    B_R>=c_D lambda ell I,
    V_R(S):=integral |q_R/Z_R|_F^2/f^(2-gamma)
                   <=C d (Lambda L_*)^2 integral f^gamma. (NSP5)

This is a bounded absolute-power coefficient potential even though no
uniform pointwise upper bound on `B_R` is asserted. The matrix numerator
uses the original departure row; no source/receiver symmetry is used.

At fixed source time and fixed cutoff `R`, numerator and denominator
solve the same auxiliary heat equation as `S` varies. The HPR/PCH
Hessian calculation therefore gives, for `S=theta Sigma`,

    -partial_theta V_R(theta Sigma)
       >=[2(2-gamma)/gamma]
            integral f^gamma |grad B_R|_Sigma^2.    (NSP6)

Also `V_R` decreases in Loewner covariance order. Both statements follow
from convexity of `(f,q)->|q|^2 f^(gamma-2)` and do not require a bounded
posterior ratio. Smooth cutoff/positive-density approximations justify
the identities; NSP5 supplies a finite frozen-observation envelope.

One may first apply any fixed common observation, including rational
velocity convolution, at this frozen physical time: include its noise
in the latent prior and retain the original row as a label. The same
scalar kernel comparison proves NSP5. If that observation varies with
physical time or future age, its derivative is a separate current.

## NSP3. Matching the Gaussian geometry to stable age scaling

In free coordinates `Y_s=X_s-sV_s`, put `L_s=(-s I,I)^T` and
`kappa=2/sigma>1`. For a terminal time `t` and lag `h=t-s`, define

    Sigma_(s,t)=integral_s^t (t-r)^(kappa-1) L_r L_r^T dr.

Then

    partial_s Sigma_(s,t)=-h^(kappa-1) L_s L_s^T,
    L_s^T Sigma_(s,t)^(-1)L_s
                         =2(kappa+1)h^(-kappa) I.  (NSP7)

To check the second identity, shear to `s=0`. The scalar block entries
are

    [ 2h^(kappa+2)/(kappa(kappa+1)(kappa+2)),
       -h^(kappa+1)/(kappa(kappa+1));
      -h^(kappa+1)/(kappa(kappa+1)), h^kappa/kappa ].

The bottom-right Schur complement is `h^kappa/[2(kappa+1)]`.
This covariance has the stable kinetic spatial and velocity scales.

Choose `R(h)=delta h^(1/sigma)` and `S=theta Sigma_(s,t)`. Condition
NSP4 holds if `theta>=4(kappa+1)delta^2`. Meanwhile

    Z_(R(h))=c_sigma delta^(2-sigma) h^(kappa-1).

For sufficiently small fixed `delta`, one can choose a nonempty amplitude
interval with

    4(kappa+1)delta^2 <= theta
        <=c lambda ell c_sigma delta^(2-sigma),

where the fixed upper constant `c` is small enough. This is possible
because `delta^2/delta^(2-sigma)=delta^sigma` tends to zero.

Apply PMP's exact decomposition at the instantaneous cutoff `R(h)`.
For `f_(s,t)^theta=mu_s*g_(theta Sigma_(s,t))`, its physical derivative is

    partial_s f
      =(1/2) D_s^2:(q_R-2theta h^(kappa-1)f I)
        + (L_(>R)^*mu_s)*g_(theta Sigma_(s,t)),       (NSP8)

with any actual sources also retained. No derivative of `q_R` or of
the cutoff is added to this identity: it is an operator decomposition
of `partial_s mu_s` at the displayed instantaneous cutoff.

The first matrix in NSP8 has a positive lower ratio of order
`h^(kappa-1)` to `f`, by NSP5 and the amplitude choice. The usual
absolute-power integration by parts and Young inequality therefore
bound its contribution to `partial_s integral f^gamma` by

    C gamma(gamma-1) h^(kappa-1)
                             integral f^gamma |D_s B_R|^2
      <= -C_gamma (gamma-1) h^(-1)
                                    partial_theta V_(R(h))(theta Sigma).
                                                               (NSP9)

NSP7 and NSP6 give the second step. Structural constants include the
fixed `delta` and ellipticity bounds, and stay bounded for gamma near
one. NSP9 is an exact small-channel HPR analogue, with the expected
factor `gamma-1` and logarithmic age scale.

## NSP4. The two unpaid interfaces are material

First, the remaining finite-rate channel in NSP8 is part of the actual
generator. At the matched cutoff its rate is of order

    R(h)^(-sigma)=delta^(-sigma)/h.

Its contribution has not been converted into a coefficient-potential
difference. A generic `H/h` estimate does not close HPR's rectangle.
Fixed current-velocity rational convolution can pay full collision
operators under the retained cutoff assumptions of RDG, but it creates
the exact spatial transport current recorded there.

Second, the normalized numerator `mathcal Q_(R(h))/Z_(R(h))` changes
with age. The heat dissipation NSP6 and Loewner monotonicity hold with
that cutoff frozen. They do not identify

    V_(R(h))(theta_0 Sigma_h)-V_(R(h))(theta_1 Sigma_h)

with the scale difference of one fixed function of `h`. Arbitrary rows
may vary across mark scales. Positivity of the unnormalized PMP kernel
as `R` increases does not give the needed monotonicity after division
by `Z_R`, nor eliminate its age variation. HPR's logarithmic telescope
therefore has not been supplied by NSP9.

These gaps prevent a full-phase conclusion, which would also conflict
with the inherited actual phase-singular examples. After fixed rational
velocity convolution, the intended spatial occupation question remains
consistent, but its physical current must still be paid. GMS supplies
moments and spatial exhaustion; RDG and TSO retain the critical current
coefficient one. NSP1--9 improve the frozen small-channel interface and
do not replace any of those actual-law gates.

In particular, GMS removes large actual increments and retains a lower
floor only on a fixed increment ball. The present invocation of PMP's
full Gaussian-tilt bounds is not automatically an identity for that
modified row. Applying the same scheme after GMS requires a suitable
truncated positive factorization; its availability is not asserted here.
