# Individual fidelity stops pay the binary crossing current

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.

The stopping rule here is applied separately to each original path.
Consequently EVERY fresh opposite-label partner from the same surviving
population satisfies the same gap bound. This is different from capping
a selected pair-pressure clock and then multiplying by an unmodified
old Hessian. The conclusion pays a binary crossing current and its true
faces. It does not pay EMD's general source-age entropy weight.

## FSG1. Original paths and genuine individual stops

Work in scalar position and velocity. Let U_alpha be one fixed original
continuous sharp profile with the exact same-time modulus

    |U_alpha(t,x,v)-U_alpha(t,y,w)|
      <=(|v-w|^8+|x-y|^(8/k))^(alpha/8),  k=1+sigma. (FSG1)

Take independent original paths with conditional labels i=0,1, on
`[0,T]`, in the forward `X'=V` convention. Their martingales
`M_i(t)=U_alpha(t,X_i(t),V_i(t))` are uniformly integrable and satisfy

                         E|M_i(T)-i|<=C_T alpha.     (FSG2)

Use MRP's original full predictable even rows and uniformly bounded
initial phase supports. In particular the two-path BPT estimate gives
some fixed `0<q<min(1,sigma)` and

    E sum_(0<t<T: D_t=0, W_t!=0) |W_t|^q <=C_T,    (FSG3)

where `D=X_1-X_0`, `W=V_1-V_0`, with both crossing directions included.
The source moment version of BPT12 pays the initial phase support.
The inherited spatial atomlessness at EVERY deterministic positive time
and the absolutely continuous jump
compensators exclude velocity jumps at independent-pair meetings.

For fixed K>=1 and a genuine velocity radius R above the initial bound,
define, using the ORIGINAL profile and history,

    theta_i=inf{t:|M_i(t)-i|>K alpha},
    tau_i^R=inf{t:|V_i(t)|>R},
    kappa_i=T wedge theta_i wedge tau_i^R.

Keep the unnormalized population `t<kappa_i`. Doob's inequality for
the nonnegative submartingale `|M_i-i|` and the upper stable maximal
estimate give

    P(kappa_i<T)<=C_T/K+C_T R^(-sigma).              (FSG4)

This includes any immediate fidelity exit at time zero. Equality-level
ties do not affect the estimates: before the strict crossing, fidelity
is at most K alpha. No conditional normalization or discarded receiving
value is introduced.

At ANY bounded stopping time S in the product filtration,

                         E|M_i(S)-i|<=C_T alpha.     (FSG5)

Independence preserves each original martingale in that filtration.
In particular FSG5 pays the true POST-jump value at its own exit or at
the minimum of the two exits. It is stronger than merely paying the
probability of the deleted population.

## FSG2. Uniform phase clearance for every surviving opposite pair

Assume `alpha<=1/(4K)`. At any time when both individuals survive,

    1-2K alpha<=|M_1-M_0|
                       <=(|W|^8+|D|^(8/k))^(alpha/8).

Since `log(1-z)>=-2z` for z<=1/2,

              |W|^8+|D|^(8/k)>=exp(-32K).          (FSG6)

Define

    delta_v=2^(-1/8)exp(-4K),
    delta_x=2^(-k/8)exp(-4kK).

Then every such pair with `|D|<=delta_x` has `|W|>=delta_v`.
At a meeting the slightly stronger lower bound `|W|>=exp(-4K)` holds.

This is a deterministic support statement for the SAME U_alpha. It
therefore holds for every new independent partner drawn from the two
individually surviving populations, not just for a previously chosen
coupled pair. It also bounds any inverse power of |W| on an
opposite-label tube of width less than delta_x, with a constant depending
on fixed K. Nothing analogous is claimed for two equal-label particles.

Let `kappa=kappa_0 wedge kappa_1`, and let N_K,R be the number of
meetings in the open interval `(0,kappa)`. These meetings are transverse.
FSG3 and FSG6 give

                          E N_K,R<=C_T exp(4qK).    (FSG7)

All endpoint velocities before kappa are bounded by R. Hence the
unweighted crossing measure and every bounded-velocity first-moment
crossing measure are finite, uniformly as alpha decreases with K,R
fixed. The same inference can be made directly from BPT's tube estimate
using FSG6. No expectation limit from an unbounded crossing count is
being assumed.

## FSG3. A finite positive collision measure and an exact ordered-pair current

Write `H_t=1_(D_t>0)` away from meetings and choose its right-continuous
version at each transverse meeting. Until kappa it has finitely many
jumps almost surely. A jump at a meeting t has size `sgn(W_t)`.
If `D_0=0` and the pair survives initially, take H_0 to be the right
ordering trace; FSG6 makes that initial velocity difference nonzero.
If `kappa=0` because of an immediate exit, define `H_(kappa-)=H_0`.
Thus the zero-length balance has identical initial and terminal faces.
At the death time use the LEFT ordering trace `H_(kappa-)`, which exists.
This convention deals also with a meeting occurring exactly at death:
that meeting is excluded from `(0,kappa)` and the actual pre-death
ordering is retained in the death face.

For a smooth bounded phase test phi with bounded relevant derivatives
and stable generator, set

    G_i phi=partial_t phi+V_i partial_x phi+L_(K_i)phi

at the i-th original phase. Apply the product formula to the alive
rightmost-particle test

    1_(t<kappa)[H_t phi(t,Z_1(t))+(1-H_t)phi(t,Z_0(t))].

Its ordinary-time weighted occupation is a positive measure Gamma^ord,
defined by the corresponding expectation over `t<kappa`. The actual
row is weighted by the same nonnegative current-state factors. Its
disintegration retains the full even stable bounds wherever the
ordinary weighted measure is nonzero.

At an interior crossing the position is common and the velocity has
no jump. The test increment is

    sgn(W_t)[phi(t,X_t,V_1(t))-phi(t,X_t,V_0(t))]
       =integral_(min(V_0,V_1))^(max(V_0,V_1))
                                      partial_v phi(t,X_t,v)dv.

Define the positive velocity-interval collision measure

    M^ord(dt,dx,dv)=E sum_(0<t<kappa:D_t=0)
        delta_(t,X_t)(dt,dx)
        1_(min(V_0(t),V_1(t))<v<max(V_0(t),V_1(t)))dv. (FSG8)

Its total mass is at most `2R E N_K,R`, and its velocity sections are
absolutely continuous. The precise weak balance is

    E[H_(kappa-) phi(kappa,Z_1(kappa))
               +(1-H_(kappa-))phi(kappa,Z_0(kappa))]
      -E[H_0 phi(0,Z_1(0))+(1-H_0)phi(0,Z_0(0))]
       =E integral_0^kappa
             [H_t G_1 phi+(1-H_t)G_0 phi]dt
                       +integral partial_v phi dM^ord. (FSG9)

At kappa=T the first term is the ordinary terminal face. At an earlier
death it is the genuine post-stop phase face. If the dying particle
has an exit-causing velocity jump, that full jump appears in its
original generator on the right and its POST-jump value in this face.
The other path is evaluated at the same actual time. Using a pre-jump
velocity there would omit the exit-mark correction.

For rigor one can first stop after a bounded crossing count and use
bounded phase localization. FSG7, bounded phi and its derivatives, and
the bounded original-row generator pass the count limit. The usual
localized original Dynkin identity passes the phase limit. This proves
FSG9 without a pressure restriction, a conditional phase density, or
an invented normality of a singular subcurrent.

Equivalently, the selected rightmost velocity follows one of the two
original rows between meetings and acquires a POSITIVE velocity jump
`|W_t|` when the rightmost identity changes. These extra predictable
collision kicks are recorded by M^ord. The selected process itself is
therefore not asserted to be a new admissible original-row process.

## FSG4. The finite binary current and the remaining entropy distinction

With labels fixed at 0 and 1, the rightmost label changes at an interior
crossing by `sgn(W_t)`. Define its finite signed current

    C^I=E sum_(0<t<kappa:D_t=0)
                             sgn(W_t)delta_(t,X_t).

Its variation is at most `E N_K,R`. The original rightmost profile
increment differs from this binary increment by at most `2K alpha`
at every surviving crossing. Hence

    E sum_(crossings before kappa)
       |sgn(W)(M_1-M_0)-sgn(W)|
                     <=2K alpha C_T exp(4qK).       (FSG10)

For fixed K,R the error vanishes as alpha decreases to zero. The
initial and terminal/death profile errors are paid by FSG2 and FSG5.
This supplies a true chronological binary current and true physical
faces. The individually stopped populations also satisfy FSG6 whenever
a fresh partner is drawn from those SAME populations.

It does not assert any favorable sign of C^I. It does not replace
EMD's actual weight `B=psi(a_h(t,X_t))` by I: equal-label particles
may still have different B, and FSG6 gives no inverse-gap control for
that difference. Nor can the old unmodified full-population Hessian
be inserted after these stops. Such a replacement would again include
partners outside the individually surviving populations.

The useful completed interface is the original-profile individual
localization, its finite binary crossing current, and the exact
ordered-pair balance FSG9. A new source/entropy argument that uses
precisely this binary current, or an independently paid comparison
with the actual entropy weight, is still required for communication.

## FSG5. Conditional count potentials and exponential linear-tube control

There is a further uniform integrability consequence in the SAME
individually stopped family. For any fixed `|z|<=delta_x/2`, let N_z
count transverse visits to `D=z` before kappa. At every stopping time
S before kappa, the phase variables are bounded by R and the fixed
initial position bound plus RT. Apply BPT's conditional source-moment
estimate to `D-z,W` from S. The future surviving visits still satisfy
`|W|>=delta_v` by FSG6. Dropping survival only enlarges the nonnegative
weighted crossing sum. Therefore

    E[N_z((S,T)) | F_S]<=C_(K,R,T)  on {S<kappa}.   (FSG11)

On the dead event the future surviving count is zero. Constants are
uniform in alpha and in the displayed z range. This argument keeps a
future survival event only as an inequality between positive counts;
it is never inserted into an original compensator.

Choose an integer `m>2C_(K,R,T)+1`. Stop successively at completed
batches of m visits. Conditional Markov's inequality and FSG11 give
probability at most 1/2 of completing another batch after any completed
one. Optional induction consequently yields

    P(N_z>=n m)<=2^(-n+1),
    E exp(c_(K,R,T) N_z)<=C_(K,R,T).                (FSG12)

An initial or final visit can be included by adding at most two to
the count; the constants are unchanged after enlargement. The argument
does not assume independence of successive visits.

Let eta_delta be any nonnegative spatial probability density supported
in `[-delta,delta]`, with `delta<delta_x/2`. The one-dimensional area
formula on the actual alive paths gives

    A_delta=integral_0^kappa eta_delta(D_t)|W_t|dt
                       =integral eta_delta(z)N_z dz

for the almost-everywhere level-count version. Jensen, Tonelli and
FSG12 imply

    sup_(alpha,delta) E exp(c_(K,R,T) A_delta)
                                             <=C_(K,R,T). (FSG13)

Thus the actual LINEAR opposite-color tube clocks are uniformly
integrable, indeed exponentially integrable, after these genuine
individual stops. No velocity first moment is needed, and the
relative row is unchanged.

In fact these INDIVIDUAL stops have an additional endpoint advantage.
For i!=j, condition on the entire i-th original path. On
`0<kappa_i<=T`, its stopping time and position are then fixed, whereas
the independent j-th spatial marginal is nonatomic at that deterministic
positive time by PTC. Hence

    P(X_j(kappa_i)=X_i(kappa_i), kappa_i>0)=0.       (FSG14)

The same holds at T. Therefore a positive pair-death time kappa is
almost surely not a meeting. This uses only independence of the two
original paths and the fact that EACH individual stop is a function
of its own path; it would fail for an arbitrary pair-dependent cap.
No randomization of fidelity thresholds is needed.

Consequently, on every buffered deterministic interval `[a,T]` with
a>0, the usual pathwise simple-crossing limit and FSG13 give the L1
linear-tube trace with no death or deterministic-time atom. The full
interval `[0,T]` has the same statement when `P(D_0=0)=0`. If there
is an initial meeting, retain its outgoing one-sided initial tube
fraction (one half for an even self-similar mollifier); FSG9's initial
right-ordering convention remains the correct current face. Thus the
fractional death-atom issue from a PAIR pressure cap is not silently
reused for this independently stopped family.

Even that uniform integrability does not identify the trace of an
ARBITRARY Borel occupation carrier or a general source-age posterior.
The free singular-translation diagnostic already separates ordinary
occupation from a finite crossing-time trace. FSG13 pays the clock
and its continuous-test limit; the additional representative/entropy
interface is still required.

## Provenance

MRP/STE supply the original uniformly integrable profile martingales
and the linear error FSG2; the same input is recorded in PCP/ACS.
BPT (`../2026-11-01-window/carrier_packing_bellman_subquadratic_pair_trace.md`,
`28148ced4a1c2442c0434694431d5f1527fc4dad`) supplies FSG3.
The older SFC (`../2026-10-28-continuation/rank_sharp_pair_finite_crossings.md`,
`139bace0481dccc02c119bf866fb999184969295`) already proves almost sure
finite crossings and logarithmic count tails for the sharp limiting
family, through phase clearance. PRC already supplies the finite-count
velocity-interval representation. These mechanisms are not new here.
The exact PTC source was reread for FSG14:
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, especially PTC5's
nonatoms at every deterministic positive time.
The specific interface here is a genuine ONE-PARTICLE original-profile
fidelity stop, uniform prelimit clearance for all surviving opposite
partners, and its retained post-stop binary-current balance.
