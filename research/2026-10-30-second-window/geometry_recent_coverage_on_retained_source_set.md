# Recent occupation is positive on the retained source set

Date: 2026-10-30. Author: /root/label_geometry.
Status: written actual-law proof; independent audit requested.
This supplies the positive recent mass needed for conditional-velocity
identities on a singular source carrier. It supplies no uniform lower
density, no entropy trace, and no restriction of a continuity equation.

## RSC1. Setting and the precise assertion

Use GMS's actual bounded-jump stable law Q on [0,T]. The predictable row
satisfies lambda<=k_t(w)<=Lambda on 0<|w|<R0. Mark the fixed compact even
increment channel q Gamma(w)dw, with Gamma(w)>0 throughout |w|<R0.
The auxiliary marking seeds do not enter the original path or its control.
Write N for the selected count, W=2^(-N), rho_t=Law_Q(X_t,V_t), and
mu_t=E[(2-W_t)delta_(X_t,V_t)].

Let S be ANY fixed Borel subset of (0,T) times R^d. Retain only the births
whose physical base point belongs to S. For t>h define their recent law

    nu^S_(h,t)=h^(-1) E[ C^S_(t-h,t) delta_(X_t,V_t)],

    C^S_(a,b)=sum_(a<u<=b, selected jump)
                     1_S(u,X_u) W_(u-)/2.           (RSC1.1)

X is continuous, so the receiving and incoming physical base point agree.
The scalar mask 1_S(u,X_u) is predictable. The retained receiving source
is exactly Lambda_0=1_S Lambda; its continuations are the original actual
postmark continuations.

For every fixed h>0, on the spacetime strip h<t<T,

    rho restricted to pi^(-1)(S)
        << nu^S_h restricted to pi^(-1)(S)
        << rho restricted to pi^(-1)(S).             (RSC1.2)

Here rho=dt rho_t, nu^S_h=dt nu^S_(h,t), and pi(t,x,v)=(t,x).
The same equivalence holds with mu in place of rho, and after projecting
to the physical base. This is a SPACETIME assertion; no claim is made at
every deterministic time or every state.

Consequently, if the old occupation on S is supported in an affine
velocity hyperplane H_(t,x), then its recent conditional law is defined
and nonzero at almost every source base point, and is supported in the
same H. In d=1 both old and recent conditional velocity probabilities
equal the same point mass. After any common positive velocity convolution
one therefore has a_R=b_R on S in the exact raw-base disintegration.

## RSC2. Infinitely many actual jumps on every positive predictable time set

Put A_u=1_S(u,X_u). Since X is continuous and adapted and S is Borel,
A is predictable. For a fixed rational time interval [a,b] and epsilon<R0/2,
let J_epsilon count actual jumps in that interval for which A_u=1 and
epsilon<|Delta V_u|<R0/2. Its compensator C_epsilon satisfies

    c epsilon^(-sigma) integral_a^b A_u du
       <= C_epsilon <= C epsilon^(-sigma)(b-a)       (RSC2.1)

for all sufficiently small epsilon. The compensated count is square
integrable, with E|J_epsilon-C_epsilon|^2=E C_epsilon. Hence

    E |epsilon^sigma(J_epsilon-C_epsilon)|^2
                                      <= C epsilon^sigma.

Choose a geometrically decreasing sequence epsilon_n. Chebyshev and
Borel--Cantelli show that

    epsilon_n^sigma(J_(epsilon_n)-C_(epsilon_n))->0

almost surely. On every path with integral_a^b A_u du>0, (RSC2.1) then
forces J_(epsilon_n)->infinity. Intersecting the probability-one events
over rational intervals proves the following pathwise statement:

Every open time interval on which the S-visit set has positive Lebesgue
measure contains infinitely many actual nonzero jumps with their base
point in S and their increment inside the Gamma-positive ball.          (RSC2.2)

Indeed any such interval contains a rational subinterval with positive
S-visit measure. No independence of the control or of future path events
was used. The upper stable bound paid the square-integrable count, and
the lower stable bound gave its divergent compensator.

## RSC3. Current S-points have positive past S-time almost everywhere

For each fixed original path, apply the one-sided Lebesgue density theorem
to the measurable time set

    E_S(path)={t:(t,X_t) in S}.

For Lebesgue-almost every t in E_S, every preceding interval (t-h,t) with
0<h<t has positive E_S measure. In fact its relative E_S measure tends
to one as h decreases to zero. Fubini makes this statement valid at
dt times Q-almost every current S-point, simultaneously for all h<t.

Combining with (RSC2.2), every such current S-point has at least one, and
indeed infinitely many, actual earlier jumps in (t-h,t) whose base lies
in S and whose increment is Gamma-positive.

This is the actual infinite-activity input. A finite-activity waiting atom
with a first future jump need not have it, and does not contradict RSC1.

## RSC4. Conditional fresh-mark product makes the recent weight positive

Condition on the COMPLETE original unmarked path and predictable control.
At each actual jump u with increment w, the fresh marking probability is

    p_u=q Gamma(w)|w|^(d+sigma)/k_u(w),

with the harmless normalization of the stable reference absorbed into
k. It is positive on the Gamma-positive ball. Moreover

    E sum_(u<=T) p_u=qT,

so the sum is finite almost surely. Conditional independence of the fresh
seeds gives the exact retained-weight identity

    E[C^S_(t-h,t) | original path/control]
       =(1/2) sum_(t-h<u<=t) 1_S(u,X_u) p_u
                           product_(r<u)(1-p_r/2).  (RSC4.1)

Every product in (RSC4.1) is strictly positive because sum p_r<infinity
and 0<=p_r/2<=1/2. At each current S-point covered by RSC3, at least one
summand is strictly positive. Therefore the conditional recent weight
is strictly positive at dt times Q-almost every such point.

For any nonnegative Borel test F(t,X_t,V_t) supported on pi^(-1)(S),
fresh-seed conditioning gives

    integral F dnu^S_h
       =E_Q integral F(t,X_t,V_t)
          E[C^S_(t-h,t)|original path/control] dt/h.

The strictly positive multiplier proves the first absolute continuity
in (RSC1.2). The reverse follows from

    0<=C^S_(t-h,t)<=1-W_t<=1,
    0<=nu^S_h<=rho/h.                               (RSC4.2)

Finally rho<=mu<=2rho transfers the equivalence to mu and to its base
projection. It also holds separately on either positive initial color.

## RSC5. What this repairs, and what it leaves open

The conditional law b_R of a recent cohort is undefined where its base
mass is zero. For the actual source Lambda_0=1_S Lambda in GMS, RSC1.2
rules out that zero-mass difficulty on S at the spacetime-a.e. level used
by the source integral. Since Lambda is equivalent to the old base
population, this is also Lambda_0-almost everywhere.

For d=1, it therefore licenses the exact raw-base identity a_R=b_R on S
when PSH gives a monokinetic singular carrier. In higher dimensions it
licenses the common-hyperplane statements without an undefined recent
conditional probability. This does not identify any two collision rows.

There is no quantitative uniform lower bound for dnu^S_h/dmu on S, and
the proof does not control the limiting source trace under a simultaneous
base-observation/age limit. It does not restrict the old or recent PDE
to S. It supplies neither an entropy-production upper bound nor a
conditional-current boundary theorem. Those are separate obligations.
