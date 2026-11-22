# Same-position sharp anchors in one velocity dimension at every stable order

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **VAE35**. Status: alternative proof of an already known
auxiliary native-family exclusion; independent audit requested. This is NOT a uniform velocity Holder estimate
for arbitrary target solutions. Its unit joint sharp-modulus premise and
the resulting zero-birth nonnegative heights are essential.

## 1. Exact inputs and corrected provenance

Read in full:

* ZBU32, `research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
  exact `13364903477669cc33c67f721b252a011b191c57`.
* MAP29, `research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`,
  exact `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`.
* SER32, `research/2026-11-19-morning-continuation/notes/receiving_same_time_endpoint_records_velocity_anchor_gate.md`,
  exact `ac9c1cc7ec2967fccf3eeb8ec680136c2337a38f`.
* The finite envelope theorem, `contact_global_envelope_regularisation_and_deficit_price.md`,
  exact `6f43b8bd441121bb327946470e9a6a07cb2aa831`, and RCL35,
  `root_reference_contact_law_at_native_height_scale.md`.

SER32 already excludes same-position sharp native anchors in every
dimension when `0<sigma<1`. After this proof was written, the reviewer
recovered the stronger BSS35 source,
`communication_zero_birth_spatial_separation_and_common_velocity.md`,
exact `3ee3becaacb1938d68e77f06942fd3aa40afc01a`, which was then read
in full. Using the audited ZBT32 initial receiving tangent
`2d3abdf135c44a4660e00e345c87c8d1b40096fd`, BSS already proves a
STRUCTURAL positive spatial gap in all dimensions and all stable orders.
Thus VAE proves NO NEW ANCHOR-EXCLUSION SCOPE. It is an alternative d=1
proof through a one-jump common PHASE component and RCL's deficit-sensitive
contact price. The first version b36073fac742a8d7b7f59a227902f911345635e1
is preserved at `../versions/contact_vertical_anchor_b36073fa.md`; its
claim of new scope is superseded by this paragraph. The normalization
gate remains, and the relevant surviving native anchors are spatially
separated by BSS.

Work in the forward native convention

    Y=partial_t+v partial_x,   (Y+L_k)F_i <= A,
    F_i >= 0,   lambda <= k <= Lambda,   k(w)=k(-w),
    nu(dw)=|w|^(-1-sigma)dw.

The exact native profile U_alpha has the UNIT same-time modulus

    |U_alpha(t,z)-U_alpha(t,z')| <= d_0(z,z')^alpha,
    d_0(z,z')=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8),    (V1)

and exact anchors at one position with unit velocity separation. A
Galilean translation and reflection put them at z_0=(0,0), z_1=(0,1).
ZBU supplies the nonnegative classical heights F_i,j with original full
receivers, source A_j -> C_0, and F_i,j(0,z_i)->0 as j->infinity at each
fixed alpha. Every compact set is eventually original-source-valid.
The same source bound is valid on the expanding contact region used
below. The exact limit order is: structural geometric parameters first,
then alpha small, then the classical stage j sufficiently large.

We prove that such families cannot persist as alpha decreases to zero.

## 2. A constant-reference one-jump common component

Let (X_t,V_t) start at (0,i), i=0,1, with X'=V and the constant symmetric
lambda-stable velocity row. Stop on leaving

    O={|x|<5, |v|<5}.

There are c_*>0 and T_*>0, depending only on sigma and lambda, such that
the two LIVE endpoint laws at every 0<T<=T_* both dominate

    eta_T(dx,dv)=c_* 1_{Omega_T}(x,v) dx dv,
    Omega_T={1.4T<x<1.5T, 2<v<2.1}.                  (V2)

In particular `p_T=eta_T(Omega_T)=c_* T/100` is proportional to T.
The constant c_* can be decreased throughout without changing notation.

Proof. Split the stable process into marks |w|>r_0, r_0=1/10, and the
independent compensated symmetric smaller-mark martingale S. The first
part has finite rate. For a fixed sufficiently small epsilon>0,

    P(sup_{t<=T}|S_t|<=epsilon) >= 1-C T r_0^(2-sigma)/epsilon^2.

This follows from the square-integrable small-mark martingale and its
maximal inequality, and is at least 1/2 for sufficiently small T. On
that event write R_v=S_T and R_x=int_0^T S_t dt, so |R_v|<=epsilon and
|R_x|<=T epsilon.

Require exactly one large mark, at time u in (0,T), of size w. The
endpoint is

    V=i+w+R_v,   X=T i+(T-u)w+R_x.                  (V3)

For any target in Omega_T and any such small-mark history, the inverse
map has w in a fixed compact subinterval of (0,infinity), bounded away
from r_0, and u/T in a fixed compact subinterval of (0,1). At zero
remainder, w is in (2,2.1) for i=0 and (1,1.1) for i=1. The respective
fractions u/T lie in (1/4,1/3) and (1/2,7/11); small epsilon preserves
strict buffered versions of these intervals. The absolute Jacobian of
(u,w)->(X,V) is |w|. Thus the exactly-one-large-mark density

    exp[-lambda nu(|w|>r_0)T] lambda |w|^(-1-sigma)du dw

pushes forward to a density bounded below by a structural positive
constant on Omega_T, uniformly in the retained small-mark history.
All these paths remain in O after decreasing T_* if necessary: their
velocities have magnitude below 4 and their positions below 4T.
Integrating the small-mark event proves (V2). This argument uses the
actual killed endpoint laws, rather than subtracting an unrestricted
exit probability from a rare common component.

The phase Jacobian is specific to d=1. In higher dimensions one jump
has only d+1 continuous parameters in a 2d-dimensional endpoint space;
V2 is NOT asserted there.

## 3. The finite contact estimate needed here

Set G_i,j=exp(-alpha F_i,j/2), q=a alpha with a>=1 fixed, and

    Qbar(t)[(x,v),(x,v)]=(x-tv)^2+v^2,
    U_i,j=q(t,z)-conv_z(q(t,z)-G_i,j(t,z)),
    q(t,z)=(a alpha/2)[(x-tv)^2+v^2],
    delta_i,j=1-U_i,j.                              (V4)

All eigenvalues of Qbar and its inverse, and its velocity block, are
bounded structurally for 0<=t<=1. The quadratic is transported by Y.
At the original contacts the exponential chain rule and the height
source give

    (-Y-L_k)G_i,j <= alpha A_j/2-B_i,j,
    B_i,j>=0.

Apply the finite envelope theorem with its Y replaced by -Y. RCL's
upper deficit Dynkin inequality therefore runs in the present native
FORWARD time, under the constant lambda reference from Section 2.
For its true stop tau at exit from O or T,

    E delta_i,j(tau,Z_tau)
      <= C [delta_i,j(0,z_i)+alpha A_j T
                                      +a alpha T^(2/sigma)].       (V5)

Every true exit value is retained in the left side. Its nonnegativity
allows restriction to the live endpoint. Also
delta_i,j(0,z_i)<=alpha F_i,j(0,z_i)/2=o_j(alpha).
The constant C depends on sigma, lambda, Lambda and the fixed Qbar
bounds; it does not depend on a, T, alpha or j.

The stated classical native regularity is sufficient. The full-phase
C1,1 premise in the displayed version of the envelope theorem may be
weakened here to G locally C1 in (t,x,v), locally C2 in v, with those
derivatives continuous. Indeed common translations only in v give
0<=delta_w^2 Gamma<=C w^2 locally, which is exactly the small-mark
regularity needed by the generator. At any phase z, every supporting
slope of Gamma is also a supporting slope of the C1 obstacle at any
active contact; that obstacle has a unique derivative. Hence Gamma is
C1 in phase. Compact contact localization, joint continuity of the
obstacle and its derivatives, and convexity give joint continuity of
the phase gradient and local time Lipschitz continuity. The frozen-
representation time derivative and affine drift identity hold almost
everywhere exactly as before. Thus delta has locally bounded D_v^2 and
bounded first phase/time derivatives at this fixed stage. Full-phase
mollification proves the constant-row Dynkin inequality: the affine
drift commutator tends to zero, the constant jump operator commutes
with mollification, and the bounded full tail passes by domination.
No uniform second derivative in x has been inserted into V5.

At each live center z choose a Borel active representation kappa_i,j(z,dy).
The exact envelope identity gives

    int(1-G_i,j(y)) kappa_i,j(z,dy) <= delta_i,j(z),
    int|y-z|^2 kappa_i,j(z,dy) <= C delta_i,j(z)/(a alpha). (V6)

All selected contacts over O lie in |z|<=C(a alpha)^(-1/2)+C.
Choose j after alpha so this entire compact is source-valid and the
ZBU cutoffs vanish there. MAP's global bounds imply, on that region,

    alpha F_i,j <= C[1+(1+alpha^(-1/2))^alpha]+o_j(1) <= C_* . (V7)

The last constant is independent of small alpha and a>=1. In detail
use ZBU2 to bound the raw profile above and below, the explicit
opposite-anchor B_alpha barriers, and the uniform approximation on
this fixed-alpha compact. Therefore G_i,j>=exp(-C_*/2)=:g_*>0 at all
these contacts. It follows that

    int F_i,j(y) kappa_i,j(z,dy)
                         <=2 delta_i,j(z)/(g_* alpha).    (V8)

This checks the native floor required by RCL; a bound only on the
bounded feature would not itself imply V8.

## 4. Lift the common endpoint component honestly

Let mu_i,j be the live reference endpoint law in O. In fact its law
does not depend on j or i's field; only the initial phase differs.
By V2, eta_T<=mu_i,j. Lift eta_T through each ORIGINAL active contact
kernel kappa_i,j, and couple the two lifts conditionally independently
over their common center z. This changes no generator evaluation.
Each lifted marginal is a submeasure of the corresponding full
reference/contact lift, since d eta_T/d mu_i,j<=1.

Divide by p_T to obtain a probability law of (Z,Y_0,Y_1). With

    kappa=2/sigma-1>0,

V5--8 give, after j tends to infinity at fixed alpha,

    E F_i,j(T,Y_i) <= C[A+a T^kappa]+o_j(1),
    E |Y_i-Z|^2 <= C[A/a+T^kappa]+o_j(1),           (V9)

where A can be any fixed structural upper bound for A_j. Crucially
the source alpha A T and the common mass cT cancel. This is different
from the spatially separated rare-flight source ledger.

## 5. Parameter closure at fixed native geometry

All constants in this paragraph are structural. Enlarge C in V9 and
take A>=1. Choose H>=16 C(A+1). By ZBU12, two own-height-H contacts at
the same time satisfy

    W_j(T,Y_1)-W_j(T,Y_0)
                            >=1-2alpha(H+c_0)-o_j(1).   (V10)

Choose L>4(H+c_0+1). Choose epsilon_*>0 so small that any two phases
within Euclidean distance epsilon_* have d_0-distance at most e^(-L).
Next choose a large enough that C A/a<=epsilon_*^2/512. Finally choose
T>0 small enough that

    T<=T_*,  a T^kappa<=1,
    C T^kappa<=epsilon_*^2/512.                     (V11)

This is possible exactly because sigma<2. None of these choices
depends on alpha or j. V9, Markov's inequality, and a union bound
then leave positive probability on which simultaneously

    F_0,j(T,Y_0)<=H,  F_1,j(T,Y_1)<=H,
    |Y_0-Z|<=epsilon_*/2,  |Y_1-Z|<=epsilon_*/2.

Choose j sufficiently large at the fixed alpha so the same positive
probability survives the o_j(1) terms. At one such pair the exact
profile U_alpha, its classical approximation, and V1 give

    1-2alpha(H+c_0)-o_j(1)
       <=W_j(T,Y_1)-W_j(T,Y_0)
       <=exp(-alpha L)+o_j(1).                     (V12)

Let j tend to infinity. For sufficiently small alpha, V12 contradicts
L>2(H+c_0). This excludes the declared d=1 same-position sharp family
for every 0<sigma<2.

The argument tolerates a sufficiently small fixed spatial anchor gap:
V2 persists for |x_1-x_0|<=cT after shrinking its common rectangle,
and all subsequent estimates change only by structural factors.
The permitted cone is fixed only after V11's T is fixed.

## 6. Exact surviving obligation

A velocity-only bad-seminorm normalization does not automatically give
V1 or ZBU's nonnegative zero-birth heights. An available joint estimate
with constant C>1 gives a barrier birth height (C-1)/alpha; divided by
the rare component cT this does not vanish. SER32 already identifies
this precise obstruction. Neither the present sharper contact price
nor the all-order d=1 overlap calculation removes it.

Thus VAE is an alternative proof of a known native exclusion, not a
new target theorem, not a proof of uniform vertical Holder regularity,
and not an all-dimensional phase-overlap theorem. The next executable
question is a sharp-pair selection or nonnegative-height construction
that places a target-failure family in this near-vertical cone while
retaining zero birth and a structural source rate.
