# Squared posterior ambiguity controls the full positive binary current

Date: 29 October 2026. Author: `/root/binary_current`.
Status: written auxiliary proof; author reconstructed; independent review requested.
The exact unrestricted target in `../../launch_message.txt` remains unresolved.

## SAC1. Statement

Let a finite nonnegative tagged prior of mass at most one carry a binary tag
`I`, a latent phase `Z`, and an arbitrary latent increment-even multiplier
`lambda <= k(w) <= Lambda`. The coefficient may retain the whole physical
past. Observe `O_h=Z+Y_h`, where `Y_h` is independent reference noise with
strictly positive smooth density `g_h`. A physical-time coordinate may be
observed exactly; the argument applies separately to each time section.

Suppose the velocity scores of this SAME reference density satisfy

    |D_v g_h| <= L1 h^(-1/sigma) g_h,
    |D_v^2 g_h| <= L2 h^(-2/sigma) g_h.                 (SAC1.1)

Here matrix norms are fixed Euclidean norms. These are precisely the
relative first/second score bounds proved for the triangular reference in
BDC2, by its two-half convolution. They are hypotheses of the general
lemma, not assumed for an arbitrary observation kernel.

Write

    p_h = density of O_h,
    b_h = E[I | O_h],       v_h=b_h(1-b_h),
    a_h(w)=E[k(w)|O_h],     c_h(w)=Cov(I,k(w)|O_h),
    A2_h = integral p_h v_h^2.

The unnormalized conventions are used for a subprobability prior. On the
zero-mass prior all quantities below are zero. Define the full centered
binary passive current by the symmetric cutoff limit

    T_h = integral p_h(o) integral
          [2 c_h(o,w)(b_h(o+(0,w))-b_h(o))
           -a_h(o,w)(b_h(o+(0,w))-b_h(o))^2] nu(dw) do,

    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.           (SAC1.2)

Then the cutoff limit is finite and

    (T_h)_+ <= C h^(-1) A2_h,                         (SAC1.3)

where C depends only on d,sigma,lambda,Lambda,L1,L2. This is the
LITERAL full current with the original coefficient, not solely its
covariance summand and not a generator evaluated under a changed law.

The stronger local bound proved below is useful: for any measurable set
E of observation points, the current restricted to departures in E
satisfies the same estimate with `integral_E p_h v_h^2`.

## SAC2. The posterior Hessian retains one ambiguity factor

Set `q_h=p_h b_h` and `r_h=p_h(1-b_h)`. If both tag masses are positive,
strict positivity of g_h gives q_h,r_h>0. Convolution preserves both
relative score bounds. Consequently, for `ell=log q_h-log r_h`,

    |D_v ell| <= C h^(-1/sigma),
    |D_v^2 ell| <= C h^(-2/sigma).                    (SAC2.1)

Indeed `D^2 log q=D^2q/q-Dq tensor Dq/q^2`, and the same applies to r.
Since b is the logistic function of ell,

    D_v b = v D_v ell,
    D_v^2 b = v D_v^2 ell
               +v(1-2b) D_v ell tensor D_v ell.       (SAC2.2)

Thus `|D_v^2 b| <= C h^(-2/sigma) v`. Also
`D_v log v=(1-2b)D_v ell`, so

    v(o+(0,z)) <= exp(C |z| h^(-1/sigma)) v(o).      (SAC2.3)

For `|w| <= rho_h=h^(1/sigma)`, the integral second-difference formula
and (SAC2.2)--(SAC2.3) therefore yield

    |b(o+w)+b(o-w)-2b(o)|
                    <= C v(o) |w|^2 h^(-2/sigma).    (SAC2.4)

All constants are prior-independent. If one tag has zero mass, b is
constant and every displayed current vanishes, so that case is already
covered.

## SAC3. Small marks use evenness; large marks use the negative square

Exact binary conditioning gives

    c_h(o,w)=v_h(o)[k_1(o,w)-k_0(o,w)],
    |c_h(o,w)| <= (Lambda-lambda) v_h(o),             (SAC3.1)

where `k_i=E[k|O_h,I=i]`. Both a_h and c_h are even in w. Pairing w
and -w in (SAC1.2), its integrand becomes

    c_h(o,w) delta_w^2 b_h(o)
       -(a_h(o,w)/2)[(delta_w b_h(o))^2
                              +(delta_(-w)b_h(o))^2].       (SAC3.2)

For small marks discard the nonpositive square term, and use SAC2.4
and SAC3.1. At each departure point this is bounded above by

    C v_h(o)^2 |w|^2 h^(-2/sigma).

Its integral over `|w|<rho_h` is at most `C v_h(o)^2/h`.

For large marks use square completion BEFORE discarding the negative
square. For either sign of w and every real delta,

    2 c_h delta-a_h delta^2 <= c_h^2/a_h
                   <= ((Lambda-lambda)^2/lambda)v_h^2.     (SAC3.3)

The stable mass of `|w|>=rho_h` is `C rho_h^(-sigma)=C/h`.
Integrating (SAC3.2)--(SAC3.3) proves SAC1.3, and also its restriction
to any departure set E.

Finiteness of the full centered current follows independently from the
ordinary score bounds: small centered covariance and squared-increment
terms are bounded by `C |w|^2 h^(-2/sigma)` and large terms by a constant.
Thus the cutoff passage does not infer integrability merely from a
one-sided estimate.

## SAC4. Relation to the saved frontier and exact limitation

FFR9/BCI gave, for a fixed finite annulus A,

    (T_(h,A))_+ <= C nu(A) integral p_h v_h.

SAC retains `v_h^2`, pays ALL receiving marks, and gives the exact
infinite-activity scale cost `1/h`. It improves the general full-current
bound obtained by estimating the centered covariance through BDC2.3,
but is not a macroscopic communication estimate. In particular

    A2_h <= (1/4) D_h,     D_h=integral p_h v_h,

and the reverse Jensen inequality needed to replace A2_h by D_h^2 is
false: ambiguity can be concentrated on a rare observation event with
posterior close to one half. Small total Bayes risk alone does not make
`A2_h/D_h` small. This precise distinction is essential.

For BDC's actual stopped LSP law, its Dini bound consequently gives

    integral_0^T integral_0^H (T_h)_+ dh dt
          <= C integral_0^T integral_0^H A2_h dh/h dt ->0.

This is a fixed-law microscopic tail. A family-uniform tail or a
fixed-positive-horizon vanishing bound is not asserted. The finite-alpha
sharp-profile field differs from the binary tag, and applying SAC to its
binary limit does not authorize interchanging the physical/auxiliary
limits. The original two-anchor martingale structure remains an unpaid
input for a complete target argument.

## Dependencies and review scope

- `../2026-10-28-window/finite_annulus_binary_current_interface.md`,
  blob `285ea5ffaa043239b39d03eff8d15cad518e093a`: exact BCI current identity.
- `../2026-10-28-continuation/row_binary_dini_commutator.md`,
  blob `194f213fa829d6d1ce9edbb10fbb0aae07b642ec`: SAME triangular reference
  score bounds BDC2 and actual-law Dini input BDC1.
- `../2026-10-28-window/root_final_frontier_reconstruction.md`,
  blob `e3cc9a687ee4e84e91eb84321e2d316b4a9d96fb`: earlier fixed-annulus
  corollary FFR9 and its exact nonuniformity limitation.

SAC2--SAC3 are elementary calculations written here. No new external
theorem, source-receiver symmetry, or Markov uniqueness is used.
