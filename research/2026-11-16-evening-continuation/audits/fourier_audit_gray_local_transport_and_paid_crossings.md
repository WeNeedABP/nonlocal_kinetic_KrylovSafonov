# Independent audit of gray-localized transport with paid crossings

Date: 2026-11-17 UTC. Reviewer: `/root/fourier_contrast`.
Verdict: **NO_GAP_FOUND** at the stated actual one-color calibration scope.
This is a mathematical reconstruction, not a formal verification or
external expert certification. The reviewer did not co-develop GTC.

## Frozen target and dependency boundary

The complete reviewed target is GTC26 v1,
`../notes/challenge_gray_local_transport_cost_with_paid_separated_crossings.md`,
Git blob **f3b1e327575ff1359550a885592dce3d20fb42f3**.

I read the relevant complete constructions and checked their current
hash bindings:

- RGT26 v1, `afec2527e8471fb27d532a8d132757bf1a0653e4`;
- WTO26 v1, `b64d972b2497c5c97e9c12eac563623037a5600e`;
- FHT26 v1, `59f372111cdefc55f49fb4f71256df63fdf7123c`;
- RGT's independent audit,
  `0c5b98aeef2cbfb1de6a39fdc1a03b2e42139bda`;
- SLT26's full Student sender and receiver tail proof.

This audit reconstructs the all-terminal-cell extension, translated
relative tails, source mass, actual reward/work, and the uniformly
paid separated crossings. The fixed LRE template, its nested collars
and terminal volume, and NLA's smooth-stage actual-law construction
are the previously audited inputs used by RGT/WTO; I do not claim to
have repeated their full external template construction here.

## 1. Constants and the all-cell norms

The stated constants give

    G=phi_* c^2 rho^3,
    H=phi_* c rho=G/kappa_tpl^2.

In particular H>1; the displayed stronger lower bound G>1000 is
consistent with the exact fixed numbers. Both constants are fixed
before N and the remote scale R. The amplitudes satisfy

    A_N=r^2(c rho^2)^N,
    D_N^osc=r(c rho)^N,
    c rho^2=kappa_tpl^2<1<c rho.

All bump supports are pairwise disjoint and each bump vanishes on
a fixed collar of its terminal cube boundary. Therefore the global
supremum, gradient and Hessian norms of their sum are the maximum
of the individual bounds, up to the one fixed unit bump constant.
There is no factor equal to the number of terminal cells. This
justifies GTC9 globally, including at the interfaces of cells.

The global Lipschitz bound also controls pairs in different cells;
one does not need to interpolate separately inside each cube.

## 2. The complete relative perturbation estimate

Write E_B=int|mathscr D_B| dnu. On the translated root,

    mathscr D_B
      =g(v)^(-1)[delta_w^2(gB)-B(v)delta_w^2g].

The global supremum and Hessian of gB have the common factor
g(v_R), since B is supported in the fixed-size remote root and
the relative derivatives of the Student ground are bounded.
At senders in that root, division by g(v) cancels this factor.
For the Cauchy measure, integrating

    min(C epsilon c^N |w|^2, C epsilon A_N)

at the split |w|=ell_N gives C epsilon c^N ell_N. This is
C epsilon D_N^osc. The subtracted ground-potential term costs
only C epsilon A_N. The argument is a full integral; no remote
tail has been dropped. The terminal lower bound in GTC7 pays it.

At a sender of last active generation k<N, the bump vanishes at
the sender and every terminal support is at distance at least
c_0 ell_(k+1). The common amplitude and the COMPLETE natural
rate above that distance give

    E_B <= C epsilon A_N/ell_(k+1).

The exact relative factor is

    [A_N/ell_(k+1)]/[c^k ell_k]
       =(c rho)(c rho^2)^(N-k-1)<=c rho.

This is large but independent of N. It is absorbed into the once
chosen epsilon. Summing descendant derivative bounds would have
been an unjustified stronger estimate; the proof does not do so.
The fixed collars cover child boundaries and the other branches.

Outside the root, its fixed interior collar separates every bump
support by c_0 r. The complete natural rate is O(1/r), so high
senders have E_B<=C epsilon A_N/r<=C epsilon r, paid by the
fixed high-sender background mass.

For low senders |v|<=epsilon_0 R, B(v)=0. Every nonzero receiver
lies near A R e_1, has ground O(R^(-4)), and has mark length
comparable to R. The TOTAL support volume is at most C r^3,
regardless of N. Both receiving directions therefore give

    E_B <= C epsilon A_N r^3 R^(-8)/g(v).

This is at most C epsilon r^5 times the EXACT factor in the
low-sender lower bound GTC6. It remains relatively small as R
increases. Replacing it by a uniform absolute O(epsilon) error
would not have sufficed; GTC retains the required relative tail.

Finally the spatial cutoff has scale R. On the bump support,
|v|=O(R), so its transport derivative is bounded independently
of R. The oscillating phase contributes epsilon A_N/ell_N,
and the other cutoff terms contribute only C epsilon A_N.
Thus the complete forcing is O(epsilon D_N^osc), supported in
terminal cubes where GTC7 applies. This proves GTC10.

## 3. Selector margin, range and the same actual payoff

The new paired mass differs from the old mass by at most E_B,
the signed paired integral by at most E_B, and the transport
target by 2|TB|. Hence the old inequality

    |a_mid A0-I0|<=(d_mid-epsilon_*)S0

implies a new margin of at least epsilon_*/2 after choosing the
fixed perturbation epsilon sufficiently small. Explicitly the
needed loss is bounded by

    (a_mid+d_mid-epsilon_*/2)E_B+2|TB|,

which is O(epsilon S0). All midpoint and halfwidth constants
belong to the one fixed original interval. Also S_new>=S0/2.

In particular S_new retains a global lower bound c R^(-8) on
the implantation box. The RGT tanh selector with b_R a small
fixed multiple of R^(-8) therefore stays in the SAME original
interval and has the exact new transport target. Its paired
increment and envelope are even in the physical mark. The
perturbation has uniformly small amplitude and leaves a fixed
closed gray interval strictly inside (0,1).

The outer time-position gluing is exact: where it transitions,
the implantation cutoffs and their derivatives vanish. Both
the baseline and selected rows then solve the baseline equation.
At every finite N,R all the required individual phase and
scaled small-mark bounds are finite; no uniform derivative
bound is claimed. Thus the same smooth-stage actual natural
law is available. The field has zero terminal remainder and
the sole later forcing a(t)psi_R(x). Bounded actual Dynkin gives
GTC14 under the FINAL row, not under the comparison baseline.

## 4. Local gray cost on the true parent population

The terminal cubes have total volume at least r^3 phi_*^N.
Taking a fixed core fraction in each cube costs this fraction
only ONCE. It does not give an additional exponential loss.

On the common time-position core, every velocity core has

    TB=epsilon D_N^osc cos(t/ell_N).

The background transport is bounded uniformly in N,R. The set
of times where |cos(t/ell_N)|>=1/2 has measure at least |J'|/3
for all large N. Since D_N^osc grows, the background cannot
cancel the added transport on these times. The complete field
remains gray there and eta(v)>=c R^(-8). Therefore its local
velocity integral is bounded below by

    c R^(-8) D_N^osc r^3 phi_*^N
        =c r^4 R^(-8) H^N.

The parent lower mass is an actual-law statement. The exact
identity L_q^g(1/g)=-(L_q g/g)(1/g), with the full original
even-row Student potential bound, gives a uniform fourth
velocity moment from the eta start. Jensen applied to X'=V
then gives E sup_(t<=T2)|X_t|^4<=C. The growing position core
B_(delta_x R/8) consequently has parent probability at least
one half for all large R, uniformly in time and N.

Applying the deterministic lower bound on that event and then
taking expectation does not condition a compensator on its
future. It proves GTC18. With R=R0 H^(N/16), the resulting
lower bound is c H^(N/2), as asserted. The reward amplitude
has not been scaled down.

## 5. Fidelity and counted future work are paid under that row

The same moment estimate and psi_R(x)<=|x|^2/R^2 give
EY<=C R^(-2) and EY^2<=C R^(-4). The fixed genuine reset
counter has deterministic compensator a_* t, and its first
two moments follow from the counting martingale identities.
No independence of its terminal value and Y is needed.
Cauchy--Schwarz gives E[(1+C_T)Y]<=C R^(-2).

Before the reward strip the exact conditional value U at each
true reset is E[Y|F_t]. Reset compensation thus bounds the
literal product receiving fidelity by E[C_T Y], proving GTC22.

Let M_t=accumulated reward+U(t,Z_t)=E[Y|F_t]. Its jump is
exactly Delta U. The ordinary square identity bounds complete
future work by EY^2. In the product C_t M_t^2, the reset jump
contains the TRUE receiving square

    [accumulated reward+U(t,X_t,v)]^2.

It is nonnegative. Hence the work weighted by C_(t-) is at
most E[C_T Y^2]. Since 0<=Y<=1, Cauchy--Schwarz bounds this
by C sqrt(EY^4)<=C R^(-2). This gives GTC23. Replacing C_t
by a terminal count is also valid: its conditional expectation
at time t is C_t+a_*(T-t), which is controlled by the ordinary
and counted work already present. Every physical mark and the
canonical natural drift are unchanged.

## 6. Uniform velocity modulus and complete separated crossings

FHT's fixed-template geometric sums give the critical exponent
beta=log(kappa_tpl^2)/log(rho) in (0,1) and a uniform C^beta
seminorm for the translated background hierarchy. The baseline
has a uniform bounded velocity gradient and range. Neither
time-position cutoff depends on velocity.

For the all-cell perturbation, global interpolation gives

    [B]_C^beta
      <=C(epsilon A_N)^(1-beta)
             (epsilon D_N^osc)^beta
      =C epsilon r^(2-beta)[c rho^(2-beta)]^N.

The bracket equals one by the definition of beta. This proves
the uniform global velocity modulus, including pairs in distinct
terminal cells. Rapid time oscillation does not alter that claim.

For fixed 0<a<b<1, the modulus excludes a crossing at all
|w|<=r_(a,b), for a strictly positive structural radius. On
the remaining marks the crossing indicator is at most (U+U')/b.
The sender contribution is bounded by the full Student rate
above that fixed radius. For the receiving term, use exactly

    eta(v)Q(v,w)=q(v,w)g(v)g(v+w)/Z.

After changing variables u=v+w and using q<=Lambda, the full
Student convolution is at most C_(a,b)eta(u). This does not
assume sender-receiver symmetry of q. Both contributions are
therefore bounded by C_(a,b)int eta U. Integrating against the
SAME actual parent and applying GTC22 proves GTC26, with rate
O(R^(-2)). The squared crossing energy is smaller because
|Delta U|<=1.

## Accepted conclusion

GTC gives a genuine local gray-restricted absolute transport
divergence with vanishing stated one-color ordinary, product,
and counted fidelity/work. It simultaneously pays all jumps
crossing each pair of fixed separated levels. Thus that absolute
transport quantity is a strictly stronger surrogate than the
desired separated crossing trace under these hypotheses.

The receivers move to remote velocities; the fixed-gap later
spatial reward varies in its spatial scale with N. The actual
row, field and reward agree at each finite stage. There is no
nondegenerate second color or native failure-sequence coarse
face, and no all-positive-exponent target counterexample. The
uniform positive velocity exponent is explicitly compatible
with the construction. These scope restrictions are retained.

