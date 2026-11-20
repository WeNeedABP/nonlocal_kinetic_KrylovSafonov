# Direct native history control for the arithmetic-height bridge

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: auxiliary classifier theorem on the SAME original current,
future-clock and receiver law. It removes a feature-freezing obligation
for the specific arithmetic-height bridge. It neither closes the signed
rectangle nor establishes the unrestricted target.

## E1. Exact source inputs and new object

The complete current/carrier arguments were read in
`research/2026-11-19-duality-regularisation/notes/mollification_full_phase_actual_clock_history_risk.md`,
Git blob `f6fc988984a0e66f1d371c4c5d73feb1272dadf9`, and
`mollification_mirror_clock_exponential_feature_risk.md`,
Git blob `31c4716bdcd5fa6fab244a338ba2447c36b1d9fd`.
The current nonnegative height fields and full original source convention
are those explicitly assumed in `duality_power_height_native_entropy.md`.
The latter source's independent overlap parameter is denoted k here;
the physical original variance mark is Q to avoid a collision of symbols.

Let a=sigma/2 in (0,1), and use the original stable variance measure
`nu(dQ)=c_a Q^(-1-a)dQ`. An incoming phase point is Z=(X,V), with
an original finite nonnegative history measure mu_i for colour i. Its
actual current bridge W_s, 0<=s<=1, starts at zero and has generator

    (Q/2) A_s:D^2,     0<A_s<=C I.                       (E1)

The full original row, Q label and incoming-history dependence stay
attached to W. In particular W is the genuine continuous martingale
representing that same physical current mark; no Gaussian endpoint law
is substituted. The upper matrix bound is the actual Stein-bridge
bound used in the inherited current realization.

Let `H_i,post=H_i(t,Z+E_v W_1)>=0` be the actual receiver height. At a
finite classical stage it is conditionally integrable. Define

    U_i(s)=E[1+tau H_i,post | actual Stein information at s],
    g_i(s)=U_i(s)^(-p),       p>1, tau>0.                (E2)

All future clock data is conditioned exactly as in the mirror observer.
The strictly future clock is independent of the actual incoming history
and current bridge. The independent Gaussian sample is unrevealed.

The observed density at fraction s uses the actual centre

    O=M_r Z+D_r W_s+G_(b[Gamma_r+Q(1-s)D_r D_r^T]),      (E3)

where `M_r(x,v)=(x+r v,v)`, `D_r=(r I,I)^T`, b>0 is fixed, and a
Gaussian indexed by C has ACTUAL covariance 2C. Its weight is g_i(s),
not the pre-current feature and not a square-root bridge feature.

## E2. Conditional Jensen moves the weight to the actual receiver

Since u->u^(-p) is convex,

    g_i(s)<=E[(1+tau H_i,post)^(-p) | Stein information at s]. (E4)

The Gaussian observation kernel in E3 is measurable with respect to the
current Stein information and the fixed future clock. Multiplying E4
by that nonnegative kernel and taking expectation shows that the actual
observed population is dominated pointwise by

    n_i^end(y)=E[(1+tau H_i,post)^(-p)
                         G_(b[Gamma_r+Q(1-s)D_rD_r^T])
                               (y-M_r Z-D_r W_s)].          (E5)

This is an output density domination. It does not replace the process,
change its compensator, or claim a pointwise comparison of H_i at the
intermediate physical phase point. Every original post-current receiver
is included in E5.

For `Phi_k(a0,a1)=(a0^(-k)+a1^(-k))^(-1/k)`, k>0, coordinatewise
monotonicity and `Phi_k<=min(a0,a1)` imply

    int Phi_k(n_0,n_1)
       <=int Phi_k(n_0^end,n_1^end)
       <=error of any binary classifier for (E5).         (E6)

Thus it suffices to classify the actual endpoint-weighted population
through the actual intermediate observation.

## E3. Receiver-to-observation noise on the literal mirror carrier

Undo M_r and put `Z_post=Z+E_v W_1`. Then the observation is

    M_r^(-1) O=Z_post+N_end,
    N_end=E_v(W_s-W_1)
             +G_(b[Sigma_r+Q(1-s)E_vE_v^T]).              (E7)

This is an exact identity. It has no original-velocity forecast drift
error and no height/source replacement error.

For every 0<ell<sigma, the martingale second moment and Jensen give

    E[|W_1-W_s|^ell | incoming history,Q]
                      <=C_ell[Q(1-s)]^(ell/2).            (E8)

Indeed `E|W_1-W_s|^2=E int_s^1 Q tr A_u du<=C Q(1-s)`.
No endpoint conditioning or source inequality is applied to E8.

Use the mirror normalization of the complete source read above. Namely,
with `L=||E_v^T Sigma_hat^(-1)E_v||`,

    ell_b=L/[b r^(2/sigma)],
    k_b(Q,s)=Q ell_b/[1+bQ(1-s)ell_b],
    u=bQ ell_b=Q L/r^(2/sigma),
    nu(dQ)k_b(Q,s)ds
      =c_a b^(-1)r^(-1)L^a
                   u^(-a)/[1+(1-s)u] du ds.               (E9)

The normalized future-clock/(u,s) measure Pi_mir is independent of r
and b. Its fraction marginal is `u^(-1-a)log(1+u)du`, and all u^(ell/2)
moments are finite for ell<sigma. All positive inverse-Gramian moments
are finite; the needed mixed positive/inverse moments remain exactly
those in the source's M7 proof.

After scaling by `A_r=diag(r^(1+1/sigma),r^(1/sigma))`, E8 contributes
at most `(u(1-s)/L)^(ell/2)`. The remaining-current Gaussian contributes
`[b u(1-s)/L]^(ell/2)`. The future Gaussian contributes the same
finite `L^a (tr Sigma_hat)^(ell/2)` moment as before. Therefore

    E_(Pi_mir,actual current,Gaussian) rho_0(N_end)^ell
             <=C_ell r^(ell/sigma),    0<b<=1,            (E10)

where `rho_0(x,v)=|v|+|x|^(1/(1+sigma))`. The constants are uniform
in the actual incoming point and original row. The position part needs
only the smaller moment ell/(1+sigma). An explicit fixed-b constant
can be retained outside 0<b<=1.

The same argument, using `E|W_1|^ell<=C Q^(ell/2)`, gives

    E_(Pi_mir,actual current)|W_1|^ell<=C_ell r^(ell/sigma). (E11)

This will pay receivers outside a fixed enlarged box. It is an error
estimate on a retained part of the original law, not a discarded tail.

## E4. Receiver-native hypotheses and the full-tail classifier

Let B be a fixed compact incoming phase box. Take a fixed enlarged box
B_plus containing every z+E_v w with z in B and |w|<=d_B, for some
fixed d_B>0. Suppose on B_plus there is the SAME original clipped
field w_alpha in [0,1] with sharp modulus

    |w_alpha(t,z)-w_alpha(t,z')|<=rho_0(z-z')^alpha.       (E12)

The actual receiver heights obey on this box

    H_0(t,z)>=w_alpha(t,z)/alpha-c_floor,
    H_1(t,z)>=(1-w_alpha(t,z))/alpha-c_floor.             (E13)

Outside B_plus only H_i>=0 and the bound on g_i are used. At fixed
alpha, boxes and finite lag floor, the original classical approximation
errors in E12--13 are removed first. These are explicit native premises;
an arbitrary endpoint height does not satisfy them.

Set r=exp(-sigma z). Choose the source's constants b0,c_f with
`gamma=4b0<1`, `2b0 c_f<=1/2`, and work in

    z>=z0>=max(1,2c_floor/b0),  alpha z<=c_f.             (E14)

The receiver low and high sets, intersected with B_plus, are separated
by at least exp(-gamma z). On its wrong receiver level set, each endpoint
feature is at most `(1+tau b0 z/2)^(-p)`. The nearest-set classifier
of M_r^(-1)O can err only on this paid wrong-feature mass, on
`rho_0(N_end)>=exp(-gamma z)/2`, or on a receiver outside B_plus.
Empty low/high sets use the same available-colour convention as the
inherited proof.

For original total incoming/time/birth mass at most Mbar, E10--11 and
Markov's inequality give

    R_height(z):=int_(Pi_mir,Omega) int Phi_k(n_0,n_1)
      <=C Mbar[(1+c tau z)^(-p)
                  +exp(-ell(1-gamma)z)
                  +d_B^(-ell)exp(-ell z)].              (E15)

All physical marks, both endpoints and original receiving tails remain
in the estimate. No incoming feature is frozen, and no comparison with
an immutable original colour or with a future physical-time feature
has been used. The endpoint colour is still the original native feature
index; its scalar field is the same w_alpha in E12.

## E5. Width-independent risk-log history for the actual bridge

Let M denote the actual unweighted incoming mass, including any original
bounded mark-rate factor. The complete observed height populations have
mass at most M. Enlarge any smaller feature-mass logarithm to this M.
The perspective concavity of `R log(eM/R)` and E15 yield

    int_(Pi_mir,Omega) R_height log(eM/R_height)
      <=C Mbar[(1+tau z)^(-p)log(e+tau z)
                                      +(1+z)e^(-d z)]     (E16)

with d>0 structural after fixing ell and gamma; the fixed box margin
is retained in C. Since p>1, the right side is integrable over z>=z0.
Using E9 and |dr|/r=sigma dz gives, for every finite native window
`z0<=Z<=c_f/alpha`,

    int_(exp(-sigma Z))^(exp(-sigma z0)) dr
      int_Omega E_future int nu(dQ) int_0^1 ds
             k_b(Q,s) R_height(Q,s) log(eM/R_height(Q,s))
      <=(C/b) Mbar
         int_z0^infinity [(1+tau z)^(-p)log(e+tau z)
                                      +(1+z)e^(-d z)] dz. (E17)

The exact inverse-b mirror factor remains. No infinite-lag-width bound
at FIXED alpha is asserted: the native overlap floor must still be
removed in the declared order. All physical parameters and the finite
native window are fixed first, then the classical j errors are removed
at fixed alpha, then the outer native limit is taken.

## E6. What this closes and what it does not

E17 controls the history risk of the ACTUAL arithmetic-height bridge.
It needs no same-carrier source-freezing theorem and no absolute
square-root capacity transfer. This is specific to convex F_p of the
conditional mean of the original endpoint height; it does not apply to
the prior coherent square-root construction by changing its name.

The remaining complete-rectangle obligations include the exact current
entrance heat increment, signed physical height-generator cancellation,
true exit/localization passage, and strict domination of all surviving
history costs by the same observed coarse common component. E17 is a
summability theorem, not the required strict quantitative comparison.
