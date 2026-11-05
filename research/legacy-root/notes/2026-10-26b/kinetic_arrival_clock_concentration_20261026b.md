# Actual arrival clocks can concentrate under bounded transverse inflow

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: auxiliary construction, self-checked; independent audit requested.
This concerns the TIME projection of a spatial exit law, not merely its
velocity projection. It does not construct solution colors, disprove
time-visible interior overlap, or refute the target Hölder theorem.

Inputs: IM2 in `invariant_measure_probe.md`, frozen
f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676, as explicitly retained in BEO1;
`boundary_exit_uniform_integrability_obstruction_20261026b.md` (BEO);
`transverse_boundary_exit_obstruction_20261026b.md` (TBO); KTP and TER.
The new phase is the ballistic arrival clock r+x/v. It cancels transport
but has a nonlinear reciprocal jump map. The estimate below retains and
controls that error on one thin spatial boundary layer.

## KAC1. Finite-shell input and one smooth terminal test

Fix sigma in (0,2) and the IM2 finite-shell circle generators

    L_N phi(y)=PV int [phi(y+z)-phi(y)]
                                  b_N(y,z)|z|^(-1-sigma)dz,
    b_N(y,z)=a0+e sum_(j<=N)
                     1_(1/n_j<=|z|<2/n_j) cos(n_j y).

Their fixed positive bounds are lambda0,Lambda0; they are even in z,
and their invariant probabilities mu_N satisfy BEO1's concentration and
uniform mixing assertions. In particular choose smooth periodic tests
0<=phi_N<=1 such that

    int phi_N dH ->0,          int phi_N dmu_N ->1.       (KAC1.1)

Here H is normalized circle Haar measure. To obtain them from BEO1's
sets E_N, first take a compact subset carrying all but o(1) of mu_N's
mass, then an open enlargement of arbitrarily small additional Haar
measure, and a smooth cutoff between them. Regularity of finite Borel
measures on the circle suffices; no invariant density bound is used.

Choose a FINITE clock A_N sufficiently large that

    inf_y Q_(A_N)^N phi_N(y)>=1-eta_N,    eta_N->0.     (KAC1.2)

For each fixed N this clock and all test constants are fixed before the
microscopic parameter epsilon is chosen. On 0<=a<=A_N,

    sup_a ||Q_a^N phi_N||_(C2) <= C_N < infinity.       (KAC1.3)

For completeness L_N=a0 L_stable+B_N, where B_N is a finite-shell
bounded operator on C2 of the circle. Its norm is finite because the
finite list of shells avoids zero and its phase coefficients are smooth.
Stable convolution contracts each derivative sup norm. The bounded
perturbation/Duhamel formula and Gronwall therefore prove KAC1.3, for
example with exp(A_N||B_N||_(C2->C2))||phi_N||_C2.
No estimate uniform in N or in A_N is required.

## KAC2. An exact admissible original kernel and its construction

Use fixed positive velocity intervals

    J=(19/32,11/16),       J0=(5/8,21/32),

and a fixed smooth probability density H0 compactly supported in J0.
Choose a bounded, bounded-away-from-zero smooth function a(v), equal
to v^(1+2sigma) on a neighborhood of J. For epsilon>0 set

    ell=[(sigma+1)A_N epsilon^sigma]^(1/(sigma+1)).      (KAC2.1)

Inside 0<x<ell and v in J define the ORIGINAL physical-time kernel

    K_(N,epsilon)(r,x,v,w)
       =a(v) b_N((r+x/v)/epsilon, xw/(epsilon v^2))
                                                |w|^(-1-sigma). (KAC2.2)

Outside that region use a(v)a0|w|^(-1-sigma). The coefficient is
measurable and increment-even. Its lower and upper stable constants
are min(a)lambda0 and max(a)Lambda0, independent of N and epsilon.
The backward kinetic motion is literally X'=-V. The kernel is not a
modified transport equation.

For each individual N,epsilon there is an explicit actual law. If n_max
is the largest selected frequency, choose r_min smaller than
epsilon (inf J)^2/(ell n_max). For |w|<r_min all finite-shell indicators
vanish at every state. The small-jump kernel is then exactly
a0 a(v)1_(|w|<r_min)|w|^(-1-sigma).

Construct its velocity process by the bounded time change of the
additive symmetric truncated stable process, with inverse clock
int a(V)^(-1). Integrate X'=-V in physical time. Interlace finite
proposals of all |w|>=r_min with dominating intensity
max(a)Lambda0 |w|^(-1-sigma), accepting at the actual coefficient ratio.
Between proposals restart the same small-jump construction. This gives
the claimed kernel exactly, including its zero symmetric compensated
velocity drift. It is a finite interlacing for every individual pair
N,epsilon, not a rough limiting-process assertion.

## KAC3. Spatial clock and the reciprocal-map error

Consider a receiver entering x=ell with v in a fixed compact subinterval
J_in of J, at an arbitrary physical clock r_0. Until velocity exit from J,
parameterize by traveled distance s, so

    x_s=ell-s,       dr_s/ds=1/V_s,       0<=s<=ell.

The spatial-clock velocity kernel is K/V. Put

    y_s=(r_s+x_s/V_s)/epsilon modulo 2pi.

The deterministic transport contribution cancels exactly:
d r_s/ds+(d x_s/ds)/V_s=0. At a velocity jump w the phase increment is

    j(w)=-x w/[epsilon v(v+w)],

when the endpoint remains in a fixed positive neighborhood. Its linear
comparison mark is z(w)=-xw/(epsilon v^2). Since a(v)/v=v^(2sigma),
the linear-mark jump operator is EXACTLY

    epsilon^(-sigma) x^sigma L_N.                     (KAC3.1)

This follows by the change w=-epsilon v^2 z/x and evenness of b_N in
its second argument. All symmetric truncation compensators cancel in
paired form; no first-order drift is suppressed.

For any periodic C1 test g and v in J, the actual phase operator differs
from KAC3.1 by at most

    C ||g||_(C1) [1+epsilon^(-sigma/2) x^(sigma/2)].   (KAC3.2)

Here actual exit endpoints can be evaluated using any fixed smooth
velocity cutoff equal to one on a neighborhood of J and supported in
a larger positive interval. This gives a bounded extension even when
an exit jump crosses v=0. Its contribution from jumps beyond a fixed
small velocity radius is bounded by C||g||_infinity.

To prove the remaining estimate, take |w|<=c0 with c0>0 fixed so
v+w stays in that positive neighborhood. Then

    |j(w)-z(w)|<=C(epsilon/x)|z(w)|^2.

Thus the test discrepancy is bounded by
C||g||_C1 min(1,(epsilon/x)|z|^2). Scaling the stable integral gives

    int min(1,(epsilon/x)|z|^2)|z|^(-1-sigma)dz
                                      =C_sigma(epsilon/x)^(sigma/2).

Multiplication by epsilon^(-sigma)x^sigma proves KAC3.2. The fixed
large-w tails of both actual and linear comparison operators contribute
only the stated constant. This proof also works for x<=epsilon; no
unjustified relative small-error assumption is made there.

## KAC4. Absolute Duhamel error on the thin layer tends to zero

Let

    A(s)=epsilon^(-sigma)(ell-s)^(sigma+1)/(sigma+1),
    g_s=Q_(A(s))^N phi_N.

Then A(0)=A_N, A(ell)=0, and
partial_s g_s=-epsilon^(-sigma)x_s^sigma L_N g_s.
Apply the ordinary stopped Dynkin formula to the smooth bounded
extension of g_s((r+x/v)/epsilon), stopping on velocity exit or s=ell.
KAC3 cancels the comparison generator exactly. By KAC1.3 the absolute
remaining expectation is at most

    C_N int_0^ell [1+epsilon^(-sigma/2)x^(sigma/2)]dx
       <=C_N[ell+epsilon^(-sigma/2)ell^(1+sigma/2)].    (KAC4.1)

The spatial-clock jump kernel on J is still even and has structural
stable upper bounds. The standard stopped large-jump/small-martingale
estimate gives

    P(velocity exits J before reaching x=0)<=C ell     (KAC4.2)

uniformly for the stipulated starting velocities in J_in.
The constant depends on their fixed margin, not on N or epsilon.

At a successful spatial exit x=0 the phase is EXACTLY r_exit/epsilon.
The endpoint extension at an unsuccessful velocity exit is bounded by
one, so KAC1.2 and KAC4.1--2 yield, uniformly in entry clock and velocity,

    E[1_(successful exit) phi_N(r_exit/epsilon)]
      >=1-eta_N-C_N[ell+epsilon^(-sigma/2)ell^(1+sigma/2)]. (KAC4.3)

With KAC2.1, the nontrivial error power is

    epsilon^(-sigma/2)ell^(1+sigma/2)
        =[(sigma+1)A_N]^((sigma+2)/(2(sigma+1)))
                              epsilon^(sigma/(2(sigma+1))) ->0. (KAC4.4)

For each fixed N, choose epsilon sufficiently small to make all these
errors tend to zero along N. This order of choices avoids any need for
a uniform long-time derivative estimate for the circle semigroup.

## KAC5. Fixed bounded inflow and concentrating physical arrival times

Use TBO's fixed narrowing tube

    0<x<L-r/2,       0<=r<2L,

and inject with the SAME bounded density H0 at its right boundary for
0<r<L. Take L>0 once, sufficiently small for the original even-kernel
maximal estimate on a fixed velocity margin to have failure probability
at most 1/8 up to physical duration 2L. Constants use only the fixed
ellipticity tuple and velocity intervals.

For example the event |V_s-V_birth|<=1/128 puts velocities in the fixed
interval [79/128,85/128] compactly inside J. It implies entry into x=ell
with that fixed margin, for ell<L/4. Before this entry the receiver cannot
return through the right boundary, since V>1/2. The event of reaching
the layer in this interior velocity set before any relevant stop is
measurable at the entry time and has probability at least 7/8.

Apply KAC4 by the actual strong Markov property at this entry, without
conditioning on a favorable future velocity event. After entry successful
paths remain in J and hit x=0 before collapse. Indeed every path which
stays in J until that hit satisfies exactly TBO's speed bound

    r_exit<=r_birth+(32/19)(L-r_birth/2)
                                <=35L/19<2L.           (KAC5.1)

Put E'_N={y:phi_N(y)>=1/2}. Its Haar measure tends to zero because
H(E'_N)<=2 int phi_N dH. Equations KAC4.3 and Markov's inequality for
1-phi_N imply that each launch has probability at least 7/8-o(1) of a
successful spatial exit with r_exit/epsilon mod2pi in E'_N.

Let M_N be the TIME projection of the complete high-boundary exit law,
and set

    A_N^time={r in [0,2L]:r/epsilon_N mod2pi in E'_N}.

Choosing epsilon_N->0 sufficiently small after the fixed N-level inputs
gives, for all sufficiently large N,

    M_N(A_N^time)>=3L/4,
    |A_N^time|<=2L H(E'_N)+4pi epsilon_N ->0.           (KAC5.2)

Thus the actual physical arrival-time projection itself has no uniform
Lebesgue absolute-continuity modulus under fixed bounded transverse
inflow. The kernel, all noise, and the literal kinetic motion are retained;
the fixed ellipticity constants and tube do not vary with N.

## Scope for TER and the exact target

BEO/TBO already obstruct generic outgoing velocity density domination.
KAC obstructs the TIME projection as well, using a different phase and a
proved nonlinear reciprocal-map error. It supplies a concrete reason
not to infer a temporal-density estimate merely from bounded inflow,
transversality, and small macroscopic velocity fluctuations.

It does not give disjoint near-extremal solution-colored populations.
The construction concentrates at the spatial boundary x=0; its focusing
layer ell_N shrinks. Inside the tube, r+x/v still depends on velocity,
and no fixed positive interior-width concentration or time-visible
occupation-overlap obstruction has been proved. In particular it does
not refute TER's time-erased overlap, KSO's desired interior overlap,
or a temporal reveal estimate which uses the actual PFG/SPE solution
prediction and energy constraints. Those remain separate obligations.
