# Joint phase BV regularity of the Galilean reset record

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary consequence of audited GPR, author checked.

Use GPR's exact actual reset law, stopping rule, and Galilean record (Y,U).
Assume additionally that the receiving density H is bounded and BV with
compact support in (-r,r). Its zero extension is used below. No regularity
of the original coefficient is imposed. This note adds phase regularity;
it does not assert regularity of the conditional physical clock.

The formulas are written in GPR's forward absolute-clock convention. For
a backward comparison use Y=X-u s with physical s=s_i-elapsed_time. Then
replace the factor t in the parameter identity by s. The BV bound uses
max|s| TV(psi)+||psi||_L1, so it is again structural in the fixed physical
cylinder. Separate elapsed clocks for different starts are not identified.

For any BV gate psi, write the jointly defined measure family

    M_{u,psi}(dy)=E integral_0^tau xi_t psi(t)
                            (V_t-u)^2 delta_{X_t-ut}(dy)dt,

and

    N_{u,psi}(dy)=E integral_0^tau xi_t psi(t)
                               (V_t-u) delta_{X_t-ut}(dy)dt.

On |u|<=r the first measure has GPR's BV density m_{u,psi}. In distributions
of (y,u), the exact parameter identity is

    partial_u m_{u,psi}
          =-2 N_{u,psi}+partial_y m_{u,t psi}.       (GJB1)

Here the right side is read after integration against du. The survival
factor xi is independent of the chosen receiving parameter u: it uses the
TOTAL hazard integrated over all receiving marks. This is essential.

To verify the sign and the identity, differentiate
(V-u)^2 phi(X-ut,u) under its finite path-time integral. The derivative is

    -2(V-u)phi+(V-u)^2[-t partial_y phi+partial_u phi].

Integrating the total u derivative against a compactly supported test and
moving derivatives to measures gives GJB1. Equivalently, the derivative
of delta_{X-ut}(dy) with respect to u is t partial_y delta_{X-ut}(dy).
This distributional calculation does not differentiate an arbitrary choice
of spatial density representative.

The total variation of N_{u,psi} is bounded by

    ||N_{u,psi}||_TV <= D ||psi||_L1,     D=R+r.

GPR controls ||partial_y m_{u,t psi}||_TV uniformly in u. The elementary
BV bound

    TV(t psi)<=T TV(psi)+||psi||_L1

therefore implies a uniform finite-measure bound for partial_u m on every
compact receiving-velocity interval. Together with GPR's partial_y bound,
the joint density m(y,u)=m_{u,a}(y) is BV in (y,u) on R x (-r,r).

Since GPR also gives a uniform essential bound on m, multiplication by the
bounded BV density H and zero extension produce

    zeta(y,u)=(q/D^2)H(u)m(y,u) in BV(R^2).          (GJB2)

For clarity, the singular product term m D H uses the BV trace in u and is
bounded by the uniform essential bound of m times TV(H), integrated over
the bounded spatial support. In the stopped source cylinder that support
lies in one fixed compact interval because |X_t| and |ut| are bounded.
Alternatively choose H smooth, in which case the product rule is ordinary
and no trace language is needed. Constants depend on the fixed source
geometry, T,q,R,r,Lambda,sigma, the gate BV norm, and ||H||_BV, not on
microscopic coefficient oscillation.

The same argument works for a pre-reset likelihood cap: before the first
reset its disabling indicator and total hazard are common to every
receiving parameter u, and a triggering reset is retained. The capped
Galilean density consequently has the same type of joint BV bound.

This regularity can justify weak-to-total-variation interpolation for
families of THESE Galilean record measures. It does not automatically
extend to the actual process after continuation from a random record time.

Nor does joint BV control conditional clock affinity. For deterministic
straight paths X_t=x_i+c t, with c>r and t in a fixed interval, put
t_i=(y-x_i)/(c-u). The literal GPR pressure record density is

    (q/D^2) H(u)|c-u| a(t_i)xi_(t_i)
                            1_{t_i in clock_interval}.

For example take a=1 on the clock interval; the survival factor is positive
and BV there. All the displayed factors are included in the record law.

It has joint BV bounds. For two distinct x_i, the conditional record clock
at a common (y,u) is the distinct Dirac mass at (y-x_i)/(c-u). On any common
phase region the clocks are mutually singular. This is an auxiliary
geometric example, not an admissible stable-noise law or a target
counterexample.
