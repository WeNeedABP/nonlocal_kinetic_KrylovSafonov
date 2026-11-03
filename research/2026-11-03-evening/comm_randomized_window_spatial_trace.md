# A macroscopic random time origin pays the spatial trace of a microscopic window

Date: 2026-11-03. Author: `/root/communication2`.
Status: complete auxiliary candidate; independent audit requested.
Abbreviation: RWT. The same successful ORIGINAL-path population now has
a paid spatial copy and an ideal two-mark channel approximation. The
remaining obligation is cross-color overlap of its selected incoming
population; no such overlap or target resolution is claimed.

The original-law spatial trace OLU is an inherited theorem, not a new
claim of this note. The new step is to give FSW an independent
macroscopic random time origin. This changes the selected-time measure
bound from a microscopic inverse-time factor to the NUMBER of inspected
blocks. That number can grow slowly while all the trace and residual
errors tend to zero.

## RWT1. Exact inputs and the original ordinary-time trace

Use the original MRP sharp family on one fixed horizon `[0,T_*]`, with
the same initially measurable bit I, common field U_alpha and clipped
color c_alpha, original even row in `[lambda,Lambda]`, and `X'=V`.
The original wrong-color mean, clipped-source total variation and jump
energy are O(alpha) on this horizon. The actual row may read the whole
original history. It will not read the independent timing variables
added below.

The inherited OLU theorem applies to this exact original law. Write

    q=1+sigma,
    theta=beta/(d+sigma+beta)>0,
    ellog(s)=1+log(2+s)/log(e+log(2+s)),
    r(s)=[ellog(s)/s]^theta,

where `0<beta<min(1,sigma)` is the fixed actual moment exponent.
For `s>=s_0` and `alpha s<=q`, OLU2.3 gives

    integral_0^(T_*) E Var(I | t,X_t+exp(-s)G)dt
        <= C_* r(s).                                     (RWT1)

Here G is independent standard spatial Gaussian noise, and time is
observed exactly. The risk means the risk of the tagged ordinary-time
occupation population. OLU proves it from actual capped receiver
counts, with the original process and all its future paths retained.
No spatial density or source--receiver symmetry is assumed.

Exact input: `../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
frozen `dff516979027fa63cb85d0d789f7e5fd17514f06`, read completely.
FSW's actual clock and residual construction is
`comm_first_successful_actual_annular_window.md`, frozen
`715c3031a1debbc5c35b9dd35e296d39ec309258`, independently audited in
`defect_audit_first_successful_annular_window.md`, frozen
`2c954a0492fb217ccb5fd96bded7a65f4d811943`.

## RWT2. Random origin, first success, and actual stopping

Fix `0<a<b<T_*`, put `L=b-a`, and choose R,delta,N with

    0<delta<1/8,       h=R^sigma,       Nh<=T_*-b.

Choose `S` uniform on `[a,b]`, independent of the ENTIRE original
physical path and potential clock, and reveal it at time zero. The
physical process and row are unchanged. In blocks

    [S+jh,S+(j+1)h],       j=0,...,N-1,

use exactly FSW1's successful clock: two guaranteed lower-tag marks
in the prescribed separated time intervals, both in R K, and no other
potential mark larger than delta R. The one-block success probability
is

    p_delta=c_K exp(-C delta^(-sigma))>0,                  (RWT2)

independently of the incoming history, S and R. Let J be the first
successful index. On success set

    A=S+Jh,       T=S+(J+1)h;

on total failure cap T at `S+Nh`. Because S was revealed initially,
these block ends and their first successful selection are genuine
stopping times in an independently enlarged filtration. The selected
successful START A is generally anticipatory, exactly as in FSW.

The success probability is

    p_* = 1-(1-p_delta)^N.                                (RWT3)

It is the same conditional on the full incoming history at S. In
particular `P(I=i,success)=p_* P(I=i)`: the successful population has
the original tag proportions. Previous failed blocks still affect its
selected incoming state. No such state is replaced by the state at S.

Original optional sampling gives

    E |c_alpha(T,Z_T)-I| <= C_* alpha.                    (RWT4)

No inverse single-block success probability occurs in RWT4. Failure
paths remain in this stopped endpoint identity; later conditional
claims divide by the total successful mass p_*, when necessary.

## RWT3. The selected actual population is dominated by ordinary time

For `i=0,1` let mu_i^succ be the subprobability measure of
`(T,Z_T)` with tag i on success. Put

    nu_i(dt,dz)=dt P(I=i,Z_t in dz),       0<=t<=T_*.

For every nonnegative measurable test Phi,

    integral Phi dmu_i^succ
      =sum_(j=0)^(N-1) E[1_(J=j)1_(I=i)
                Phi(S+(j+1)h,Z_(S+(j+1)h))]
      <=sum_(j=0)^(N-1) E[1_(I=i)
                Phi(S+(j+1)h,Z_(S+(j+1)h))]
      <=(N/L) integral Phi dnu_i.                         (RWT5)

The last line uses the independence of S from the whole unchanged
physical path; each term is an ordinary uniform-time average on a
translated interval of length L. Every success and previous-failure
indicator was dropped BEFORE this averaging. Neither conditional
independence of the physical endpoint from success nor a stopping-time
energy estimate is asserted.

Thus, as actual tagged measures,

    mu_i^succ <= (N/L) nu_i.                              (RWT6)

The price is N, not `1/h`. The event may depend arbitrarily on the
actual path and clock; the displayed domination remains true because
only finitely many independently timed candidate endpoints are used.

For later use, the same argument pays actual endpoint energy:

    E[1_success Gamma_k c_alpha(T,Z_T)]
        <=(N/L) E integral_0^(T_*) Gamma_k c_alpha(t,Z_t)dt
        <= C_* N alpha/L.                               (RWT7)

It also avoids any ordinary-time null version set of the energy.
Combining RWT7, RWT4 and the pointwise lower-row comparison for a
compact velocity copy of width R gives selected-population risk at
most `C_* alpha(1+hN/L)`. This last consequence is not used to infer
the spatial trace; that trace uses RWT1 directly.

## RWT4. Risk monotonicity pays the SAME spatially copied population

For two tagged finite measures with output densities p_0,p_1, define
the unnormalized binary Bayes variance risk by

    Risk(p_0,p_1)=integral H(p_0,p_1),
    H(u,v)=uv/(u+v),        H(0,0)=0.

H is increasing in each argument and homogeneous of degree one.
Consequently, if both tagged input measures are bounded by M times
another pair, the same is true after ANY common observation channel,
and their output risks satisfy

    Risk_selected <= M Risk_dominating.                  (RWT8)

This is a measure statement about the selected population's OWN
posterior. It does not evaluate the unselected posterior as though the
population had not changed.

Apply RWT8 to RWT6 and the channel that retains exact time and observes
`X+ell G`, with

    ell=hR=R^q,       s=log(1/ell)=q log(1/R).

Under the range of s in RWT1 the result is

    E[1_success Var(I | T,X_T+ell G;
                         successful population)]
       <= C_* (N/L) r(s).                               (RWT9)

Conditioning the population on success divides the right side by p_*.
Adding an observed noisy velocity can only decrease risk, so the same
upper bound holds for the full-phase Gaussian observation with scales
`(ell,R)`, using independent spatial and velocity Gaussian components.

This is the formerly unpaid additional spatial blur on this actual
successful population. It uses the normalized common-profile theorem
OLU; it is not a generic spatial-density or covariance consequence.
The same argument does not give RWT9 with an h-independent factor for
FSW started at a fixed deterministic origin.

## RWT5. The ideal two-mark channel now has a paid observed label

On the successful block retain its TRUE incoming phase Z_A and its two
actual guaranteed marks. Delete only the smaller martingale in the
ideal comparison, precisely as in FSW3. The causal clock and
conditional orthogonality arguments apply for each fixed S and each
candidate index, and then average over S. They give

    E[1_success |V_T-V_T^A|^2] <= C delta^(2-sigma)R^2 p_*,
    E[1_success |X_T-X_T^A|^2] <= C delta^(2-sigma)ell^2 p_*.
                                                               (RWT10)

The two marks and their separated relative times have their prescribed
conditional laws independently of the selected incoming phase, after
the selected index and previous failures are retained. Their density
is not asserted for the actual endpoint. The selected incoming phase
itself remains whatever the original path reached after all failures.

After an independent Gaussian observation at scales `(ell,R)`,

    TV(Law(I,T,Z_T+G_R;success),
       Law(I,T,Z_T^A+G_R;success))
       <= C delta^gamma p_*,       gamma=1-sigma/2>0.     (RWT11)

The spatial-only observation satisfies the same bound. The risk H is
Lipschitz in the sum norm of the two tagged densities, since its two
partial derivatives lie in [0,1]. Hence RWT9 and RWT11 yield

    Risk(ideal spatially observed successful endpoint)
       <= C_* (N/L) r(s)+C delta^gamma p_*.               (RWT12)

No rough field is evaluated at an ideal endpoint in this argument.
The successful population, its label, and its selected time agree in
both laws throughout.

There is also an exact incoming interpretation. Let eta_i be the
selected successful incoming measure of `(A,X_A,V_A)` with tag i.
The ideal spatial endpoint is

    X_T^A = X_A+hV_A+(h-tau_1)w_1+(h-tau_2)w_2,

where tau_1,tau_2 are the relative times in the block. The last two
terms form a random shift bounded by `C ell`, independent of the
incoming state conditional on its selected index and time. After the
spatial Gaussian copy its kernel dominates

    c times the Gaussian of width ell/sqrt(2), centered at X_A+hV_A.

Indeed for every shift b with `|b|<=C ell`, the Gaussian translation
inequality gives `g_ell(y-b)>=c g_(ell/sqrt(2))(y)` pointwise; average
over the mark/time variables. Time T and A differ by the fixed h.
Risk monotonicity therefore also bounds the selected incoming outgoing-
position risk:

    Risk(I | A,X_A+hV_A+(ell/sqrt(2))G; success)
       <= C_* (N/L) r(s)+C delta^gamma p_*.               (RWT13)

This is a statement on an anticipatorily selected incoming population,
not an optional-sampling identity at A. It does not identify its law
with the ordinary incoming law at S.

## RWT6. All errors vanish with a legal simultaneous parameter choice

Fix any `0<a_0<1`. For sufficiently small alpha choose

    R_alpha=exp(-alpha^(-a_0)),
    delta_alpha=[log(1/alpha)]^(-1/(2sigma)),
    N_alpha=ceil(p_(delta_alpha)^(-1)
                       log log(e^e/alpha)).              (RWT14)

Then

    p_(delta_alpha)=exp[-O(sqrt(log(1/alpha)))],
    N_alpha=alpha^(-o(1)),
    N_alpha h_alpha ->0,
    1-p_* <=1/log(e^e/alpha) ->0.                         (RWT15)

Thus the whole search fits in the fixed buffered horizon. Moreover

    s_alpha=q alpha^(-a_0),
    alpha s_alpha=q alpha^(1-a_0)<=q,
    N_alpha r(s_alpha)=alpha^(a_0 theta-o(1)) ->0,
    delta_alpha^gamma ->0.                               (RWT16)

All requirements of OLU and FSW are satisfied simultaneously. Both the
ACTUAL natural spatial-copy risk RWT9 and the ideal observed risk
RWT12 tend to zero on a successful population whose mass tends to one.
The original endpoint fidelity and endpoint receiving-energy bounds
remain on that same actual population. No rare-event likelihood or
discarded physical future has entered the proof.

The compact expression `alpha^(a_0 theta-o(1))` absorbs only the
displayed logarithmic factors and the subpolynomial N_alpha. It does
not conceal a dependence on the vanishing microscopic time h_alpha.

## RWT7. The exact remaining communication obligation

RWT pays the natural spatial blur for a precisely specified random-
origin first-success experiment. It combines the already established
original-law spatial trace with the actual successful window, at
compatible simultaneous scales. It does not prove that two selected
incoming color populations have a positive common component at those
scales. Their incoming histories include every failed block, and their
initial macroscopic anchors are different.

The ideal two-mark channel is genuinely full phase and has its usual
local lower density component. A target-closing argument would still
need a structural positive overlap or encounter frequency for the
selected incoming populations at its kinetic scales, or a justified
iteration that produces such overlap from the opposite anchors.
One precise overlap quantity needs only the outgoing POSITION, not
velocity agreement. Push eta_i from RWT5 forward by
`(A,x,v)->(A,y=x+hv)`. Disintegrate against the common total incoming
time measure `vartheta(dA)`, obtaining tagged finite spatial kernels
`eta_i^A(dy)` whose total masses sum to one. Partition space into the
fixed lattice cubes Q of side ell, and put

    M_ell = integral sum_Q
                   min{eta_0^A(Q),eta_1^A(Q)} vartheta(dA). (RWT17)

The ideal spatial Gaussian-observed channel has density at least
`c ell^(-d)` whenever both its incoming y and its output lie in the
same Q: its mark shift is bounded by C ell and its Gaussian has width
ell. For each Q its two output densities are therefore at least
`c ell^(-d) eta_i^A(Q)` on Q. Homogeneity and monotonicity of H, and
`H(u,v)>=min(u,v)/2`, give

    Risk(ideal spatially observed endpoint)>=c M_ell.

Consequently

    M_ell <= C_* (N/L) r(s)+C delta^gamma p_* ->0          (RWT18)

under RWT14. A structural positive lower bound for this EXACT selected
incoming outgoing-position overlap would contradict RWT18. Such a
lower bound is not supplied here. A coupling encounter theorem that
also requires velocity agreement would suffice but is stronger than
the overlap quantity actually needed by this spatial channel.

This is narrower than a generic density theorem and stronger than
separate purity and covariance statements: the actual spatial copy,
the ideal-channel approximation, the label and the selected population
are now all the same experiment. The unrestricted target remains open.
