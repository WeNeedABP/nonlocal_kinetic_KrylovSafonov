# Warm height storage with a genuinely bounded full source

Date: 2026-11-18 UTC. Author: /root/communication.
Identifier: **WHS31**, version 1.
Status: proved one-field calibration, pending independent audit. This is
not a complementary native pair, a failure of averaged overlap, or a
counterexample to the target equation's regularity statement.

The BSC31 positive material-work improvement does not by itself force
the warm envelope height to be little-o of the center variance. The
example below has a globally bounded TWO-SIDED full stable source and
a uniformly bounded genuine initial receiving integral. Its actual
Brownian proximal law nevertheless stores a fixed fraction of that
variance at every time in a warm interval. On a fixed positive-probability
center event it also compresses positive-length parameter intervals by
a factor below one half of their free-flight expansion.

## 1. Precise assertion and source conventions

Fix sigma in (0,2), b>0 and H>0. Write

    nu(dw)=|w|^(-1-sigma)dw,
    L_1 f=(1/2) integral delta_w^2 f nu(dw),   T=partial_t+v partial_x.

Choose

    max{1, 3/(1+sigma), (2-sigma)/sigma, 1/sigma}<p<2/sigma,
    R=a^p,   0<beta<min{sigma,1,2/p},   a -> infinity.       (WHS1)

This p interval is nonempty for every sigma<2. There are smooth coercive
h_a>=1 on [0,H] x R^2, constants A,M,S independent of a, and global
initial minima m_a=h_a(0,x_a,v_a), such that

    |(T+L_1)h_a|<=A everywhere,
    |x_a|+|v_a|+m_a<=M,
    integral [h_a(0,x_a,v_a+w)-m_a] nu(dw)<=S.              (WHS2)

Use the ORIGINAL SOF/NSE proximal construction with

    Z uniform on [-3R,3R], independent of B,
    C_t=Z+sqrt(2) a B_t,
    D_a(t,x,c)=inf_v [h_a(t,x,v)+b(v-c)^2],
    X_0=x_a,
    X'_t in the actual minimizing velocity graph.          (WHS3)

An ordered joint family is obtained from the same common-noise scalar
Euler construction as SOF. No auxiliary stable law is substituted for
this physical proximal law. Then

    E D_a(0,x_a,Z)<=C(a^(2-sigma)+R^beta)=o(a^2),
    E integral_0^H (Th_a(t,X_t,V_t))_+ dt=O(a^(2-sigma)),
    E integral_0^H |V_t-C_t|^2dt=O(a^2)=o(R^2),             (WHS4)

where in a Young-measure realization the indicated integrands are
integrated against the actual selected measure. Nevertheless,

           inf_(H/2<=t<=H) E D_a(t,X_t,C_t)>=c a^2.         (WHS5)

The stronger conditional compression statement is in Section 6.
The source class is exactly the one-field bounded-source SOF class.
There is no claim that h_a and a complementary field arise from a
common sharp blow-up profile.

Dependencies read: SOF blob 8722c1037b5281e83375a0a2b2e89c891a4c2300;
NSE blob 15ac751466206b6d6582058b09d1e3eaa28de537;
NBG blob 4e800bf771666424f65c879bafbe8883890a53a2;
BSC31 v1 blob d7ac993709eb01ddea91d1eb726114624cca5700 and its
independent audit 339e55b81e0527572f742d711c38b78370837a5e.
The full source bound here repairs the explicit source defect of the
older PWS wall calibration, blob 227e05d68e8452526d7ac1992d64e3ef6136c3ad.

## 2. A two-coordinate stable tail estimate

Let L be the additive symmetric stable process with generator L_1 on
[0,H], and set Z_*=L_H, N_*=-integral_0^H s dL_s. For compact x,v,
1<=a<=R, and every prescribed K>0,

    P(v+Z_* in [R/2,3R], |x+N_*|<=C a)
       <=C_K[a R^(-1-sigma)+R^(-2sigma)+R^(-K)].             (WHS6)

Fixed enlargements of the velocity interval have the same bound. Here
and below C may depend on the fixed functions and H.

Split physical marks at delta R, with delta>0 fixed sufficiently small
after K. Two or more such marks have probability O(R^(-2sigma)). The
remaining compensated bounded-jump velocity has a tail O(R^(-K)) at
any fixed positive fraction of R. Indeed choose theta=c log(R)/R;
its exponential moment is at most

    exp(C theta^2 R^(2-sigma) exp(theta delta R)).

Take c sufficiently large for K, then delta so that c delta<sigma/2.
The exponent tends to zero, while exponential Markov's inequality
gives the asserted power tail; use both signs.

On the remaining event with exactly one large mark, its increment w
lies in [c_1 R,C_1 R]. Remove that Poisson point. Conditional on the
remaining path, the restriction |x+N_*|<=Ca restricts its time s to an
interval of length at most Ca/|w|. Integrating its ORIGINAL intensity
ds nu(dw) gives C a R^(-1-sigma). This is a positive Poisson/coarea
calculation; no feedback row, conditional replacement law or density
of a general kinetic process is used.

We will also use the elementary one-coordinate bound

              E psi((x+N_*)/a)<=C a^(-sigma)                 (WHS7)

when x stays compact and psi is bounded and vanishes near zero. The
stable random variable N_* has scale fixed by integral_0^H s^sigma ds.

## 3. The full-source field and its actual initial receiving seed

Choose smooth nonnegative functions as follows. Theta is one-periodic,
zero at the integers and equals u^2 when |u|<=0.45 modulo the nearest
integer. It is smoothly patched near the half-integers. Let chi have
support in (1,2), with chi=1 on [1.2,1.8]. Let psi be even, zero on
|y|<=d_0, equal to one on d_1<=|y|<=L, and zero on |y|>=2L.
Here 0<d_0<d_1 and L>2H+1 are fixed; Section 5 specifies the small
choices of d_0,d_1. A large fixed M_0 is chosen there as well.

Prescribe the nonnegative smooth terminal potential

    P_a(x,v)=M_0 a^2 psi((x-Hv)/a) Theta(v/a) chi(v/R).       (WHS8)

Let u_a(t,x,v) be its exact backward expectation under the FULL
constant-row additive kinetic stable law to time H. Thus

                 (T+L_1)u_a=0,  u_a>=0,  u_a(H)=P_a.

For each a the terminal function is smooth and bounded with bounded
derivatives, so differentiation of its translated expectation gives a
classical solution, including the terminal time. Set

    Psi(t,x,v)=(1+(x-tv)^2+v^2)^(beta/2),
    h_a=u_a+Psi.                                             (WHS9)

Then T Psi=0 and |L_1 Psi|<=A uniformly in all t,x,v: its second
increments are bounded by C min(|w|^2,|w|^beta), whose full nu integral
is finite because beta<sigma<2. Thus the first assertion of (WHS2)
holds globally, including every literal receiver. Psi is coercive and
at least one.

At time zero the exact free-coordinate formula is

    u_a(0,x,v)=M_0 a^2 E[psi((x+N_*)/a) Q_a(v+Z_*)],
    Q_a(u)=Theta(u/a) chi(u/R).                              (WHS10)

The important feature is that its psi factor is INDEPENDENT OF v.
By (WHS6), uniformly on fixed compact x,v sets,

    u_a(0,x,v)<=C a^2[a R^(-1-sigma)+R^(-2sigma)+R^(-K)]
                    =o(1).                                  (WHS11)

The p inequalities in (WHS1) pay all three powers, taking K large.
Therefore the global minimum satisfies m_a->1, (x_a,v_a)->(0,0).

For the full, untruncated receiving integral use

    |L_1 Q_a(u)|<=C R^(-sigma)
                       +C a^(-sigma) 1_[R/2,3R](u).           (WHS12)

Inside the enlarged interval this follows from bounded second
derivatives at scale a and bounded amplitude. Outside it, Q_a(u)=0
and the support is a distance comparable to R away. Moving L_1 in v
through (WHS10), which does not differentiate its psi factor, and using
(WHS6)--(WHS7) gives, on fixed compact x,v sets,

    |L_1 u_a(0,x,v)| <= C[
       a^(2-sigma) R^(-sigma)
       +a^(3-sigma) R^(-1-sigma)
       +a^(2-sigma) R^(-2sigma)+a^(2-sigma) R^(-K)] =o(1).    (WHS13)

At the genuine global minimum all receiving differences are
nonnegative and h_v=0. Their unpaired full integral is exactly L_1 h.
Equation (WHS13) and the uniform L_1 Psi bound prove the final bound
in (WHS2). There is no discarded remote receiver term.

Finally test the initial proximal envelope by v=Z. In (WHS10), use
Q_a<=C and (WHS7), uniformly in this possibly remote Z. The confinement
has uniform-ball mean O(1+R^beta). This proves the first bound of
(WHS4). Applying the actual BSC31 height/action and positive-work
ledger, with row one and source A, proves its other two bounds. For
fixed a this law has no explosion; the smooth field is a bounded
function plus a sublinear coercive confinement, so its winners have
sublinear growth in x on bounded center paths. Localization can
therefore be removed in those ledgers.

## 4. The actual scaled proximal graph in remote cells

Consider parameters

    Z=a(k+q) in [1.3R,1.7R],   k integer,   q in I=[1/4,3/10].
                                                                  (WHS14)

Their fraction under the uniform prior is bounded below independently
of a, since R/a tends to infinity. Put

    y=(x-x_a-tZ)/a,   w=(v-Z)/a,   eta_t=sqrt(2) B_t.

Uniformly on compact sets of t,y,w,q, and uniformly over the indicated
integer cells,

    a^(-2) h_a(t,x,Z+aw)
                -> M_0 psi(y-tw) Theta(q+w).                  (WHS15)

The convergence also holds for two derivatives in y,w. To see it,
the terminal free coordinate of the additive continuation from (t,x,v)
is exactly x-tv-integral_t^H s dL_s. Dividing its remaining stable noise
by a gives zero in probability, uniformly in t. The same is true of
the velocity noise. The cutoff chi tends uniformly to one on the
remote interior cells, and its scaled derivatives tend to zero because
a/R->0. The confinement, and its two indicated scaled derivatives,
tend to zero because R^beta=o(a^2). Bounded continuous derivatives of
the terminal factors and stable maximal tails justify the uniform
expectation passage. The small translation x_a/a tends to zero.

On a bounded center event the scaled actual minimizing objective is
therefore

    a^(-2)h_a(t,x,Z+aw)+b(w-eta_t)^2,

with limiting objective

    M_0 psi(y-tw) Theta(q+w)+b(w-eta_t)^2.                    (WHS16)

All its actual winners are uniformly confined along the trajectories
under consideration. This does not presuppose bounded y: test with
w=-q, which is a lattice zero of Theta. The exact additive expectation
at this velocity is bounded by C a^(2-sigma), uniformly in x, because
E Theta(k+(L_H-L_t)/a)<=C a^(-sigma). Its scaled confinement is at most
C[R^beta/a^2+a^(beta-2)(1+|y|)^beta]. Since h_a>=0, global minimality
gives |w|<=C(1+|y|^(beta/2)) on bounded center events. The equation
y'=w and beta<1 give a uniform bound for y on [0,H], and hence for
all winners. This supplies the compact on which (WHS15) is used.

## 5. A positive-probability center event stores order a^2 height

Set t_0=H/10. Choose a short ramp interval [t_0,t_1] of length
epsilon_t, with t_1<H/8. Let eta_* be the deterministic continuous
path equal to zero up to t_0, linear from zero to -0.45 on the ramp,
and equal to -0.45 afterwards. The event

             E={sup_(0<=t<=H)|eta_t-eta_*(t)|<epsilon_eta}     (WHS17)

has positive Brownian probability independent of a and R. This follows
directly from finitely many positive Gaussian increment probabilities
and Brownian-bridge tube probabilities on the corresponding intervals.

We now fix the constants in a noncircular order. Take
0<d_0<d_1<t_0/10 and L>2H+1. Choose epsilon_eta sufficiently small
that 2t_0 epsilon_eta<d_0/2 and
q+eta_t is in [-0.21,-0.14] after the ramp, for every q in I.
The uniform winner bound of Section 4 now fixes a constant C_* on E.
Choose epsilon_t so small that its possible displacement, together
with the pre-ramp error, gives

       0.22 t_0 <= y(t_1)+t_1 q <= 0.34 t_0                 (WHS18)

for all large a. At the limit before t_0, the test w=eta_t has zero
objective as long as |y-t eta_t|<d_0, and is its unique minimizer.
The finite-a uniform convergence and h_a>=0 imply w=eta_t+o(1).
A first-exit bootstrap with 2t_0 epsilon_eta<d_0/2 proves this relation
through t_0. Consequently |y(t_0)|<=t_0 epsilon_eta+o(1). The ramp's
bounded winners then prove (WHS18). These errors are uniform in q,k
and in all paths satisfying E; the objective depends on eta only
through its value and the stated bounds.

Choose M_0 large enough that, with

                          kappa=b/(M_0+b),

we have kappa H/4<t_0/20. The previous uniform winner bound can be
taken independent of M_0 for large a: the lattice competitor's scaled
field tends to zero for each fixed M_0. Equivalently choose M_0 first,
then reduce epsilon_t using its finite bound; none of the strict
conditions on d_0,d_1 or epsilon_eta changes. Thus the choices are
compatible. Define B_t=y(t)+tq and u=q+w, u_c=q+eta_t.

Suppose, after t_1, that B_t is in [0.15t_0,0.4t_0]. For every
u in [-0.45,0], the argument y-tw=B_t-tu is in the plateau of psi,
and Theta(u)=u^2. The limiting objective on this interval is exactly

                        M_0 u^2+b(u-u_c)^2.                  (WHS19)

Every u>=0 has quadratic cost at least b u_c^2. Every u<=-0.45
has quadratic cost at least b(0.45-0.21)^2>b(0.21)^2>=b u_c^2,
regardless of its nonnegative field cost. Hence (WHS19) has the unique
GLOBAL minimizer and minimum

    u=kappa u_c,
    d_infty=b(1-kappa)u_c^2 >= b(1-kappa)(0.14)^2>0.          (WHS20)

This is an actual receiver comparison, including all other lattice
wells and all velocities outside the plateau. Uniform convergence on
the confined compact implies that every finite-a minimizing winner
is uniformly close to this branch, and that its scaled envelope is
uniformly close to d_infty. Since B'_t=u, (WHS18), the small kappa
condition and a first-exit argument keep B_t strictly in the indicated
strip until H. The same argument applies to an actual Young-measure
winner, because its support is uniformly close to the unique branch.

Thus on E, for every good parameter in (WHS14), and all sufficiently
large a,

        D_a(t,X_t,C_t)/a^2 >= c_b>0,  t_1<=t<=H.             (WHS21)

The good prior fraction and P(E) are fixed positive constants.
Integrating gives (WHS5), including its uniformity over the entire
warm interval. The field is a globally bounded-source classical field;
no unbounded off-trajectory source is hidden in this lower bound.

## 6. Conditional inverse capture really can be too weak

Use the same residual Brownian path for the ordered SOF family, and
take the endpoints q_-=1/4, q_+=3/10 in any complete good cell k.
Before the ramp the physical velocities are

                   V_t^q=a(k+q+eta_t)+o(a).

On the ramp they remain uniformly bounded in scaled coordinates.
After it (WHS20) gives, uniformly on E,

                   V_t^q=ak+a kappa(q+eta_t)+o(a).            (WHS22)

Consequently, writing Delta q=q_+-q_-,

    X_t^(a(k+q_+))-X_t^(a(k+q_-))
       <= a Delta q[t_0+kappa(t-t_1)]
                            +C_* a epsilon_t+o(a).           (WHS23)

Here C_* includes the physical q displacement during the ramp. Choose
kappa, then epsilon_t, sufficiently small, consistent with Section 5.
Since t_0/(H/2)=1/5, (WHS23) is strictly smaller than

                       (t/2) a Delta q

for all H/2<=t<=H and all large a. Scalar order is preserved by the
original common-noise Euler family and its joint limits. Thus the
entire interval of parameters between these endpoints has its image
inside an interval shorter than half its free-flight image.

In particular no universal conditional co-Lipschitz estimate with
constant kappa_*>1/2 can hold in this one-field source class. Nor can
the corresponding conditional density cap 1/(6 kappa_* R t) for
the uniform prior [-3R,3R] hold on every residual Brownian path: the
parameter interval's mass is a Delta q/(6R), exceeding the cap times
its containing image length. This conclusion does not assume that
the endpoint map is absolutely continuous or has a density.

The statement is deliberately conditional. It does NOT prove that
two unconditional populations have disjoint laws, or rule out choosing
a different favorable residual event in an overlap argument. It shows
that bounded full one-field source, small actual initial receiver cost,
subquadratic broad displacement, and sub-variance positive material
work do not imply the hoped-for warm-height decay or a universal
conditional capture factor above one half. A closure must use further
structure, such as the exact complementary native fields evaluated
on their actual respective selected laws.
