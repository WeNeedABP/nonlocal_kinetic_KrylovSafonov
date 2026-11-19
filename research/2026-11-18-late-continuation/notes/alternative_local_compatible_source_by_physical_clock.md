# Local compatible-envelope source laws by slowing the physical clock

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **LAP31**, version 1.
Status: complete bounded-classical local-source construction;
independent audit requested. No overlap or target theorem.

RAP31 v2, `native_rough_compatible_proximal_annulus_law.md`, blob
`fb217c8fcd68b05fd27c8e870c62a6fc3f8f8e52`, proves a genuine full
stable law and a class-D source budget for a nonsmooth compatible
envelope under a global source hypothesis. This note localizes
that construction by slowing the ENTIRE physical-time generator.
The honest source stop is taken only AFTER the limiting law exists;
no convergence theorem for exit times is presumed.

## 1. Local source region and a safe center region

Let h>=0 be bounded and classical on a physical time interval I and
all original phases (y,v). Its first derivatives and velocity Hessian
are continuous and locally bounded. Assume the complete original
source inequality

    (partial_t+v dot grad_y+L_k)h<=A-R,
    lambda<=k(t,y,v,w)=k(t,y,v,-w)<=Lambda,
    A>=0, R>=0 continuous,                              (LAP1)

only on an OPEN original source region O in I x R^(2d). Receivers
are still the full globally defined velocity fibers of h. No
source is needed outside O.

Fix delta,b,epsilon>0 and T_*. Let U and the true minimizing set
M(t,x,c) be RAP2, and let q_U be RAP3's continuous margin row. Put

    E={ (t,x,c): every (t,Y,V), (Y,V) in M(t,x,c),
                                                     belongs to O }.

E is open. Indeed bounded nonnegative h gives compact minimizing
sets and locally bounded minimizing images; their graph is closed
and upper hemicontinuous. A compact minimizing set contained in
an open original source region remains there for nearby centers.

Choose any compact center set K whose interior contains the entrance
support, and whose neighborhood is contained in E. Choose a smooth
cutoff 0<=chi<=1, equal to one on a neighborhood of K and with compact
support inside E. Its physical-time support is compactly contained
in I. Define on E

    ell(t,x,c)=min_(Y,V in M(t,x,c))
                           [R(t,Y,V)+(lambda/8)A_h(t,Y,V)].

The functions A_h are continuous on compact original sender sets:
local Hessian bounds control small marks and bounded h controls all
outer marks. Thus ell is nonnegative and lower semicontinuous by
the same compact-contact argument as RAP. Extend chi ell by zero
off E; it remains lower semicontinuous because supp chi is compact
in E. All contacts used where chi>0 lie in a common source-valid
compact. In particular the original small-mark Hessian error is
uniform there. The condition on K is a REAL premise; this note does
not assert that an arbitrary desired center box satisfies it.

## 2. An auxiliary clock law with a globally valid source inequality

Use external running time s and make physical time Theta a state
coordinate. The full proposed generator is

    A_chi=chi(Theta,X,C)
                 [partial_Theta+C dot grad_X+L_qU].      (LAP2)

For an inner cutoff r>0 first construct the finite-jump process

    Theta'=chi,        X'=chi C,
    C jumps with intensity chi q_U 1_(|w|>r)nu(dw).      (LAP3)

The smooth compact cutoff gives an ordinary globally defined
free-flight ODE. Bounded-rate thinning gives the finite jump law.
No lower ellipticity is required for this auxiliary slowed process.
Where chi=0 the whole state freezes; no unpriced partial_t U remains.

Between its finitely many jumps, U along the slowed free flight
is absolutely continuous. At almost every time every active branch
has the same directional derivative. For each true contact it is

    dU/ds=chi Th(Theta,Y,V).                             (LAP4)

This follows either by the fixed-offset derivative in RAP or by
differentiating each active smooth candidate along the slowed ODE.
The envelope itself need not have a smooth minimizing map.

Multiply the finite-annulus source comparison RAP8 by chi. Wherever
chi>0, every required original source is valid by definition of E.
Where chi=0 every term is zero. Therefore the global inequality is

    drift U <=chi(A+C_epsilon)
       -chi ell-(lambda/8)chi A_U^(>r)+C_chi r^(2-sigma),
    C_epsilon=(Lambda epsilon/4)integral min(|w|^2,1)nu.
                                                               (LAP5)

The constant C_chi uses only the original Hessian on the compact
active contact set and its bounded small receiving neighborhood.
It is fixed before r goes to zero. It does not multiply the final
source budget.

## 3. Full limit before stopping

The rows chi q_U are bounded above and continuous at every nonzero
mark. The transport vector field is bounded on the compact active
region; a large receiving jump can leave that region, after which
the whole state freezes if chi=0. The usual upper-row small-jump
bracket and large-jump estimates give tightness. Smooth-test
generators converge uniformly with error O(r^(2-sigma)) to LAP2,
which is a continuous bounded generator on compact smooth tests.

Thus a subsequential limit has the exact full chi q_U jump
compensator and the exact Theta,X drifts in LAP2, with no extra
Brownian velocity part. It has no deterministic-time jumps. The
bounded continuous U terms pass at deterministic times. The costs
chi ell and fixed-annulus chi A_U^(>rho) pass by the same Fatou /
continuity argument as RAP, followed by rho decreasing to zero.
At chi=0 define chi A_U=0 even if A_U itself is infinite.

Passing the finite-law conditional inequalities against bounded
nonnegative past-cylinder tests, then using monotone class and
right-continuity, gives the class-D supermartingale

    U(Theta_s,X_s,C_s)
      +integral_0^s chi[ell+(lambda/8)A_U]du
      -(A+C_epsilon)integral_0^s chi du.                 (LAP6)

Class D follows from bounded U and the integrable total nonnegative
cost on each bounded external horizon. The proof is global for
this slowed process. No stopped-path or exit-time limit has entered.

## 4. Recovering a genuine local physical-time kinetic law

Start at physical time t_0 with compact entrance support in int K.
AFTER obtaining the full law, let tau be its first exit from int K,
capped by a fixed bounded external horizon H. Because chi=1 on a
neighborhood of K, before this honest stop

    Theta_s=t_0+s,         X'=C,
    velocity row = q_U(t_0+s,X,C,w).                    (LAP7)

At a jump exit the physical clock does not jump; the literal
receiving U is retained. Optional stopping in LAP6 gives

    E U(t_0+tau,X_tau,C_tau)
      +E integral_0^tau [ell+(lambda/8)A_U](t_0+s,X_s,C_s)ds
       <=E U(t_0,X_0,C_0)+(A+C_epsilon)E tau.            (LAP8)

This is the genuine full stable center law and local-source budget
up to the specified honest stop. If an unrestricted kinetic path
after tau is desired, paste an independent admissible constant-row
stable continuation from the literal receiving state, using the
original physical clock. The pasted law retains its predictable
even ellipticity bounds. It need not have the q_U row after tau,
and the source budget is claimed only before tau.

A Borel true minimizer attaining ell expresses the paid original
R and A_h at that contact. The full-gap payment in RAP12--13 applies
up to tau with the same structural factor, since chi=1 at every
pre-exit sender. This uses all actual receiving marks, including
the true exit overshoot. It does not evaluate R at the receiving
state after a source exit.

## 5. What remains

The construction removes the GLOBAL source premise from the
bounded-classical RAP law on every safe compact center region K.
Its source constant is the local A in LAP1; no large global source
extension constant is introduced. Global proximal uniqueness and
a limiting exit-time theorem are unnecessary.

The boundedness and full receiving regularity of h remain explicit.
A global unbounded native barrier would require a separate uniform
moment / receiving-tail passage. The safe-contact condition K⊂E
must be verified for the desired experiment. No uniform survival
probability, common two-color center component, simultaneous true
receiving overlap, or signed PES/CRV history estimate follows from
LAP8 alone. The unrestricted Hölder target remains open.
