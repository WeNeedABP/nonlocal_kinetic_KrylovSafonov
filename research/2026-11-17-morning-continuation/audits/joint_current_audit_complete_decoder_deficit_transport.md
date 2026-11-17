# Independent audit of DFT27's complete decoder-deficit transport

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Audited file: `notes/audit_pressure_complete_decoder_deficit_transport_ledger.md`.
Audited version: DFT27 v1.
Frozen blob: `e8a144624930a531cb69bd20c7247928ecfb6b1a`.

## Verdict

**NO_GAP_FOUND in the stated auxiliary identities, weighted estimates, and
fixed-test width averages.** The audit does not infer small absolute
decoder transport variation, a derivative bound for an adaptive test, or
exclusion of the limiting Borel color graph.

## 1. Exact ordinary-law subtraction

I reconstructed DFT3 directly for

    d=1-s_I H(t,PX),       D(phi)=E[d phi],
    A=V.grad_X+L_q^g.

The immutable sign does not change at velocity marks, and H is independent
of V at a fixed sender X. Thus the jump cross term between d and phi is
zero, `A(H phi)=H A phi+(PV.grad H)phi`, and the deterministic time
derivative supplies `-s_I H_t phi`. This gives exactly

    D'(phi)=D((partial_t+A)phi)-E[s_I phi T H].

Integration against zeta has the sign in DFT4. Without compact time support
the endpoint term is minus `[zeta D(phi)]`. The proof uses neither a
derivative of the rough original row nor a projected generator.

The BFM deficit is nonnegative as a COMPLETE phase measure. Its velocity
marginal is the complete Fourier sum deficit, with mass `4B_epsilon` for
the actual same-noise posterior decoder. This fact says nothing about the
sign of an individual Fourier velocity coefficient.

## 2. Full-row fixed tests and polynomial moments

For a fixed Cb2 velocity test, the full natural bound in PFM/NRS bounds
`L_q^g f` uniformly, including paired small marks, canonical drift, and
the full large receiving tail. Applying the ordinary identity therefore
proves DFT5 with the displayed test norms.

For `0<=q<p`, Holder with exponents `p/q` and `p/(p-q)`, and `0<=d<=2`,
gives exactly

    E[d<V>^q]<=2^(q/p) M_p^(q/p) (E d)^(1-q/p).

This proves DFT6, its matrix-entry/operator-norm consequence for the
fixed-dimensional affine Gram, and DFT7 under the displayed generator
growth hypothesis. A fixed spatial multiplier adds one power of V
through transport; the strict extra moment margin stated there is needed.
No conditional independence between deficit and velocity is used.

## 3. Literal marked-reset source and count weights

At an actual flagged reset, `(X,I)` does not change and the post-reset
velocity has the literal receiver eta. The jump of `(1+N)phi` consists of
the ordinary `(1+N)`-weighted phase increment PLUS one unit times the
POST-reset phi. Multiplication by d leaves this decomposition unchanged.
Thus the extra compensator is exactly `a_* D^B(phi)`, with the positive
sign in DFT8. The same H is used before and after the reset.

For velocity-only f, product disintegration gives

    D^B(f)=d_H eta(f).

This is the actual receiver identity; no incoming velocity or recent-parent
posterior has been substituted. The statement that the count has genuine
Poisson moments uses its deterministic marked intensity, not independence
from the phase process.

For `theta=1-1/r-q/p>0`, three-factor Holder with exponents
`1/theta,r,p/q` gives

    E[(1+N)d<V>^q]
       <=2^(1-theta)(E d)^theta
           ||1+N||_r M_p^(q/p).

This confirms DFT11, including the correlations allowed among all three
factors. The count source term in the integrated identity retains its
plus sign.

## 4. Fixed width, complete width average, and limitations

At each fixed positive Student width the copied total and color densities
have their actual transport derivatives. BAM supplies uniform conditional
first moments on the admitted product-born mixture, so the posterior and
outer same-noise decoder have legitimate fixed-width time derivatives.
The local quotient calculation is also reconstructed explicitly in NPD27.
This does not supply a uniform zero-width derivative bound.

Apply DFT5 at each fixed width, and then Tonelli to the nonnegative Brier
budget. The normalized complete width average is `O((L-z0)^(-1))`.
For a moment-weighted deficit, Holder over the fixed time interval and
the width interval gives `O((L-z0)^(-(1-q/p)))`; the counted version uses
theta. These are fixed-test estimates, with all test norms present.

I also checked the potential use with DPC's spatial primitive. Substituting
`phi=G f_c` into DFT4 introduces `D_H(G_t f_c)` and the corresponding
material derivatives of G on its right. Small total mass of D_H does not
by itself control these decoder-dependent derivatives. Replacing
`s_I` by `H+s_I(1-s_I H)` likewise leaves a derivative-weighted deficit.
DFT correctly leaves this issue open. NPD27 supplies one explicit
Student-scale-priced payment; it does not turn it into a free cancellation.

## Scope of the result audited

The common original bit, full natural law, actual physical time, and
post-reset source are preserved. This is a useful exact measure ledger
and fixed-test consequence of the complete native deficit. It remains
compatible with the limiting common forward color graph and does not
exclude that graph without a separately paid coercive test.
