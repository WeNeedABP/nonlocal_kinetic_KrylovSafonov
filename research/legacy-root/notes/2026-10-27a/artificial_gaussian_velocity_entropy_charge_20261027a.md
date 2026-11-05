# The positive entropy charge of an artificial Gaussian velocity

Date: 2026-10-27. Author: `/root/actual_evolution`.
Status: complete auxiliary identity and obstruction to a specific transfer;
independent review requested. This does not refute the original Hölder target.
It distinguishes GFP's genuine Gaussian receiving prior from a Gaussian
artificially inserted into the observation at every physical time.

Input read completely: `gaussian_receiver_future_position_passive_budget_20261027a.md`
(GFP), frozen `0b35293abe93a5a3a8a006d522ce33cc01f6f345`; the reviewer/author
of this note separately reconstructed that proof in
`gaussian_receiver_passive_independent_audit_20261027a.md`.

## AGC1. The modified position observer

Let an existing forward kinetic process have `X'=V`, actual velocity kernel K,
and a bounded live color F with `(partial_t+v.grad_x+L_K)F=g`. Fix A>0 and tau>0.
Write L_0 for the isotropic stable generator with measure
`|w|^(-d-sigma)dw`, and use the same characteristic-exponent normalization below.
Let G be standard Gaussian in R^d, independent of the hidden law, and C_h be
independent stable position noise whose instantaneous horizon generator is
`A h^sigma L_0`. Equivalently its Lévy intensity is
`A h^(1+sigma)/(1+sigma)` times the same isotropic stable measure.

The artificial observation is

    O_(t,h)=X_t+h V_t+h sqrt(tau) G+C_h.                 (AGC1.1)

Let k_h be the position density of `h sqrt(tau)G+C_h`. Then

    partial_h k_h= tau h Delta k_h+A h^sigma L_0 k_h.   (AGC1.2)

Put

    p(t,h,o)=E k_h(o-X_t-hV_t),
    q(t,h,o)=E[F(t,Z_t)k_h(o-X_t-hV_t)],
    m=q/p,                    U(t,h)=int q^2/p.

For the following physical identity first take smooth finite-integral laws
and tests, or use the usual truncated Itô and convolution approximation. This
identity is not a new existence assertion for rough laws.

## AGC2. Exact physical balance and the sign of the new term

The actual transport derivative in X_t cancels the derivative of the hidden
shift h V_t under `partial_t-partial_h`. The remaining uncolored equation is

    (partial_t-partial_h)p
          =C_K^h[mu_t]-A h^sigma L_0 p-tau h Delta p,

where C_K^h is the true hidden-state current with observed displacement h w.
The colored equation has the analogous attached-color current and the live
product-rule cross/source terms. Applying the perspective derivatives gives

    (partial_t-partial_h)U
       =T_K^h+A h^sigma D_0(p,m)
                  +2 tau h int p|grad_o m|^2+2C_K^h+2S_g. (AGC2.1)

Here

    D_0(p,m)=int p(o) int |m(o+w)-m(o)|^2
                                      |w|^(-d-sigma)dw do,

and T_K^h is the genuine passive current retaining the old posterior, with
observed shifts h w. The positive sign of both copied terms follows from
subtracting their heat generators in the density equation. It is not a
favorable negative diffusion that can be discarded when upper-bounding
physical information production.

If K dominates A times the original stable density, its additive passive
part is exactly `T_A^h=-A h^sigma D_0`. Thus

    (partial_t-partial_h)U
          =T_(K-A)^h+J_G+2C_K^h+2S_g,
    J_G(t,h)=2 tau h int p|grad_o m|^2 >=0.              (AGC2.2)

For an immutable attached label the cross and source vanish; J_G remains.
For a live color, C_K^h uses the full ORIGINAL K and differences of F at its
actual receiving velocity, as in LCB. Artificial Gaussian velocity has not
turned this color into a conserved label.

## AGC3. The charge can carry the entire information boundary

This can be proved with an exact frozen example. Take d=1,

    P(X=epsilon)=P(X=-epsilon)=1/2,      V=0,
    F=1_(X=epsilon),                    epsilon>0.

At each h use (AGC1.1). Then `Var(F)=1/4`. Since V=0, differentiating the
frozen observation law in h gives directly

    U'(h)=-A h^sigma D_0(p_h,m_h)-J_G(h).               (AGC3.1)

Its h=0 trace is E F^2=1/2: the two distinct spatial atoms are perfectly
resolved as all copied noise vanishes. At infinity the fixed two-atom shift
is negligible relative to the copied stable/Gaussian scale, so U tends to
(E F)^2=1/4. Gaussian comparison alone, or the relative stable derivative
bounds in GFP5, justifies this limit. Hence

    int_0^infinity [A h^sigma D_0(p_h,m_h)+J_G(h)]dh=1/4. (AGC3.2)

All terms are nonnegative, so the integrated identity follows first on finite
h intervals and then by monotone convergence.

To bound the stable term, reinterpret the independent `sqrt(tau)G` as GFP's
actual frozen Gaussian receiving velocity and take the current kernel to be
the constant stable coefficient A. This changes neither the observation nor
its old-posterior first variation. The additive passive current is precisely
`-A h^sigma D_0`, so GFP gives, whenever
`R=epsilon/tau^((1+sigma)/2)<=1`,

    int_0^infinity A h^sigma D_0 dh <= C R^(sigma/(2sigma+1)).

Consequently

    1/4-C R^(sigma/(2sigma+1))
                    <=int_0^infinity J_G(h)dh<=1/4.     (AGC3.3)

Thus the entire stable passive budget tends to ZERO while the Gaussian charge
tends to ONE QUARTER, either as epsilon decreases to zero at fixed tau, or as
tau increases to infinity at fixed epsilon. The label can be assigned by a
smooth bounded spatial function at these two atoms if desired; the statement
is about the frozen observation and does not assert that function solves the
original kinetic equation with a uniform source.

## AGC4. What the computation rules out

GFP's small full absolute budget for a wide Gaussian receiving fibre is valid.
It cannot be made into a bound for arbitrary actual priors by adding a fresh
independent Gaussian velocity to every copied observation and omitting the
resulting horizon derivative. AGC3 shows quantitatively that the omitted
positive term can carry exactly the information boundary one intended to
contradict.

A genuine Gaussian receiver velocity is part of the original initial law,
so its subsequent physical evolution must be retained. Arbitrary adaptive
kinetic evolution need not preserve that independent Gaussian product. Paying
that evolution, or a renewal/receiving identity that really supplies a fresh
product at the relevant physical time, remains a separate mathematical task.
This note identifies the precise extra term; it makes no claim against a
solution-specific way of paying it or against the exact target itself.
