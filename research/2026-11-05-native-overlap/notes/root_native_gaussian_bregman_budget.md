# A retained Gaussian Bregman budget on the actual native envelope scheme

Date: 2026-11-06. Author: `/root`. Abbreviation: NBG.

Status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This retains an additional favorable term on the original NSE selected
split-step laws. It does not prove spatial overlap or identify a
singular limiting Hessian on an ordinary-time path.

## 1. Exact inherited law and notation

Use NSE, `../../2026-11-04-window/core_native_brownian_center_envelope_law.md`,
Git blob `15ac751466206b6d6582058b09d1e3eaa28de537`, and its complete
independent audit,
`../../2026-11-04-window/root_audit_native_stochastic_envelope.md`,
blob `a2c053e34eef9ea3d125d9ea1804514f7e12084d`. Both were read.
The exact native potential, row, receiving radius, source compacts,
mesh order and stopping convention remain those of NSE.

For one label and fixed native index, write

    B=b alpha,
    G(t,x,c)=sup_v {F(t,x,v)-B|v-c|^2},
    D(t,x,c)=M(t)-G(t,x,c)>=0,
    Phi(t,x,c)=[G(t,x,c)+B|c|^2]/(2B).                   (NBG1)

The function Phi is finite and convex in c. Every active winner v
belongs to its subdifferential in c. Its upper growth is at most
quadratic, since `G<=M`; a fixed finite competitor gives an affine
lower bound. These facts justify all Gaussian expectations below.

At a mesh step, first perform NSE's actual free flight from
`(t_j,X_j,C_j)` with its chosen active velocity. Write
`(t_(j+1),X_j^+)` for the resulting time and position. Before exposing
the new Gaussian increment choose ANY active winner u_j at
`(t_(j+1),X_j^+,C_j)`. It need not be the preceding flight's winner.
Set

    phi_j(c)=Phi(t_(j+1),X_j^+,c),
    xi_j=sqrt(2)[W_(t_(j+1))-W_(t_j)],
    C_(j+1)=C_j+xi_j.

The slice phi_j and u_j are measurable before xi_j, whose conditional
law is `N(0,2h_j I)`. Include the last full Gaussian increment even
if it triggers the source-center exit, then freeze as in NSE.

## 2. The favorable term in the exact center step

Define the nonnegative Bregman gap

    R_j=phi_j(C_j+xi_j)-phi_j(C_j)-u_j dot xi_j>=0.        (NBG2)

The defining identity NBG1 gives EXACTLY

    G(t_(j+1),X_j^+,C_j+xi_j)-G(t_(j+1),X_j^+,C_j)
      =2B(u_j-C_j) dot xi_j-B|xi_j|^2+2B R_j.             (NBG3)

NSE7--8 discard the last term. Its conditional expectation is
nonnegative, while the linear term has conditional mean zero and
`E(|xi_j|^2 | past)=2d h_j`.

Combine NBG3 with the original free-flight inequality NSE9. At an
alive step this yields

    D_(j+1)+(lambda/2)h_j N_R(t_j,X_j,v_j)+2B R_j
      <=D_j+[M(t_(j+1))-M(t_j)]
        +C alpha h_j+C B^(sigma/2)h_j D_j^(1-sigma/2)
        +B|xi_j|^2-2B(u_j-C_j) dot xi_j+remainder_j.      (NBG4)

The same predictable alive-step convention as NSE applies. At each
fixed native field and localization the flight remainders sum to
o(1) under mesh refinement. The maximum increments telescope exactly
at the stopped grid endpoint.

After conditional expectation, discarding R_j first reproduces NSE's
unchanged Bihari bound on ED. Reinserting that bound in NBG4 gives

    E D_(t wedge tau)
      +(lambda/2)E sum_alive h_j N_R(t_j,X_j,v_j)
      +2B E sum_alive R_j
                                  <=C_b alpha+o(1).     (NBG5)

Thus

    limsup_(mesh->0) E sum_alive R_j<=C_b/(2b).           (NBG6)

The constant has exactly NSE's structural dependencies and is uniform
in the native index, alpha, and admitted receiving radius/localization
in its stated limiting order. No new law or original-row replacement
has been introduced. The former height and receiving-curvature bounds
are retained simultaneously with NBG6.

## 3. An exact heat-averaged positive Hessian formulation

Let P_s be the center heat semigroup with covariance `2s I` and let
`mu_j=Delta_c phi_j`, a positive Radon measure. Conditional on the
pre-increment history,

    E(R_j | past)=P_(h_j)phi_j(C_j)-phi_j(C_j)
                =int_0^(h_j) P_s mu_j(C_j)ds.            (NBG7)

For the second equality, smooth by P_epsilon, differentiate the heat
semigroup, and send epsilon down to zero. Convexity makes the measure
nonnegative; continuity and the at-most-quadratic growth of phi_j
justify the endpoint and Gaussian integrals. There is no unproved
Ito formula for a nonsmooth joint envelope in this calculation.

For `h/2<=s<=h`, the heat kernels obey the pointwise inequality

    p_s(z)>=2^(-d/2) p_(h/2)(z).

Consequently NBG6 also gives the natural-center-scale estimate

    limsup_(mesh->0)
       E sum_alive h_j [P_(h_j/2)Delta_c phi_j](C_j)
                         <=2^(1+d/2) C_b/(2b).           (NBG8)

Here `Delta_c phi_j=tr D_c g` wherever the slice has a smooth single
winner map. NBG7--8 are statements about the positive Hessian measure
even when that map has jumps or singular derivatives.

The factor h_j in NBG8 is essential. The smoothing scale is the same
order as the actual fresh Brownian center increment, and the slice
is frozen at the post-flight physical position BEFORE that increment.

## 4. What passes to native limits without a new trace theorem

On a fixed compact stopping region, define the expected positive
base work measure

    Q_mesh=sum_j E[1_alive E(R_j | past)
                         delta_(t_(j+1),X_j^+,C_j)].     (NBG9)

It has uniformly bounded total mass by NBG6 and is supported on the
fixed compact, up to the same vanishing flight overshoots as NSE.
A further subsequence of the SAME selected approximation therefore
has a positive weak work-measure limit. The height/receiver ledger
and its mass bound can be retained with that measure. Alternatively
one can retain the random positive work measures using their bounded
expected masses and compact localization.

We do NOT identify Q with
`dt Law(X_t,C_t) times Delta_c Phi(t,X_t,C_t)` for a rough limiting
profile. A measure-valued center Hessian cannot simply be evaluated
at a path, and weak convergence of the slices does not justify that
product. At fixed smooth data the ordinary Ito identification gives
the expected trace-Hessian integral; its uniform native passage is
a separate obligation.

Thus NBG supplies both an exact finite-mesh inequality and a bounded
positive retained work measure. It does not silently upgrade this to
a pointwise Hessian estimate, an endpoint Jacobian bound, or a budget
for an arbitrary convexified flow.

## 5. A diagnostic that this term actually distinguishes

The generic residual-adapted threshold that would defeat deterministic
Brownian averaging has a large NBG cost. In one dimension, take at
each step the artificial convex slice

    phi_j(c)=|c-C_j|,

and select `u_j=0` at its minimum. Then

    R_j=|xi_j|,  E R_j=2 sqrt(h_j/pi).

For a uniform mesh on a fixed positive horizon H,

    E sum R_j=2H/(sqrt(pi) sqrt(h)) ->infinity.            (NBG10)

This is only a diagnostic, not a native profile or a target
counterexample. It shows why allowing arbitrary history-adapted
thresholds in place of BCO's deterministic Hessian kernels discards
an additional estimate that the original native scheme really has.

## 6. Next mathematical use

BCO/BTA control a Gaussian-parameter image by deterministic center
Hessian heat potentials. NBG pays a related heat-averaged Hessian
on the actual feedback scheme, with its full source and receiving
ledger. A successful bridge must use this conditional fresh-increment
structure and retain the physical flight. It must also identify or
otherwise use the retained positive work measure without multiplying
unrelated weak limits. Such a bridge and the native common spatial
component remain unproved.
