# The EJC counterprofile has a diverging native source cost

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **EJS32**, version 1.
Status: a quantitative source obstruction for the SPECIFIC EJC32
countercalibration, and a same-history ordinary-time occupation bound.
No general endpoint absorption or target resolution is asserted.

The point is to distinguish a failure of a generic static fixed clock
from a failure of the native history gate. EJC32 supplies the first;
the calculation below shows a concrete original receiving resource
which its scaled profiles must pay before entering the second.

## 1. Exact experiment and one true receiving interval

Use the complete EJC32 source,
`receiving_endogenous_joint_current_fixed_clock_calibration.md`,
blob `42d141f9289e5ee63cecdf15dc866ca875d9f8b9`, with C_*=4.
Its independently audited own-fiber construction is retained without
changing the posterior or original receivers. Use also the full
ZDH32 source at blob `5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`.

In EJC's normalized coordinates, the low source is (0,0), the rare
high source is (1,R), and the main high source is (2,4R). Let

    epsilon_R=(1+R)^(-2-sigma)exp(-R^a),
    A_0(v)=int beta_0(y)K(y-(0,v))dy,
    a_0=A_0(0),
    Y_0(w)=chi(log[(A_0(w)+A_0(-w))/(2a_0)]).

All these quantities use the ACTUAL endogenous posterior, including
the opposite feature exp(-kappa). EJC's parameter choice gives

    a_0<=2E<=C epsilon_R.                            (EJS1)

Consider v=uR with u in the fixed interval J=[3,7/2]. On one fixed
small output ball about (0,uR), the full density estimates used in
EJC imply

    P_0^ideal(y)<=C g(uR),
    P_1^ideal(y)>=c g((4-u)R),
    g(s)=(1+|s|)^(-2-sigma)exp(-|s|^a).              (EJS2)

For the lower bound, use the MAIN high atom. Its spatial offset is
fixed, so STC's relative first derivative comparison and the full
lower bound K(0,v)>=c g(v) give the lower bound uniformly on that
ball. For the negative VELOCITY ARGUMENT of the main atom's kernel,
joint symmetry K(x,v)=K(-x,-v) supplies that kernel tail bound. This
does not assert posterior dominance on output balls with negative u;
only the positive-u output balls in J are used.
The constants are uniform for u in J. Since u>=3 and 4-u<=1,

    P_0^ideal/P_1^ideal <= C exp(-cR^a) ->0.

The exact symmetric contamination formula EJC12 preserves this
conclusion up to exp(-kappa). Therefore beta_0=u_posterior^2 is
bounded below by a fixed positive constant on the output ball.
Convolving that ball against the positive fixed kernel centered at
(0,uR) gives

    A_0(uR)>=c_0>0,   u in J.                      (EJS3)

Combining EJS1--3, and using chi(s)=s for s>=1, proves

    Y_0(uR)>=c_1 R^a,   u in J, R sufficiently large. (EJS4)

This is a lower bound on an INTERVAL of true marks, not only at one
rare receiving point. It comes from the far main population's actual
posterior influence, so it does not discard that population after
using it to balance the feature masses.

## 2. Physical scaling and the exact-zero-birth source obstruction

Apply EJC's physical scale h_R=R^(-sigma). The interval of normalized
marks R J becomes the fixed physical mark interval J. The low source
remains (0,0), and its own field is F_0=W with source value zero.
Its literal physical receivers satisfy

    F_0(0,0,u)>=c_1 R^a/kappa,
    g_0(0,0,u)/g_0(0,0,0)<=exp(-c_1 R^a),  u in J. (EJS5)

Suppose one tries to realize these precise values as an EXACT own
zero birth of a classical nonnegative field F_0(t,x,v), nonnegative
also for all sufficiently close future times, with an actual row
q>=ell>0 and source

    (T+L_q)F_0<=A alpha,  kappa=theta/alpha.         (EJS6)

At that source, nonnegativity and zero value imply
`partial_t F_0>=0` from the future and `D_v F_0=0`. Its velocity is
zero, so T F_0 is nonnegative there. Every receiving value is
nonnegative; the full stable generator therefore has no negative
part at this exact minimum. Restricting its genuine jump integral
only to J gives

    L_q F_0 >= ell int_J F_0(0,0,u)|u|^(-1-sigma)du
              >=c_2 R^a/kappa.

Consequently EJS6 requires

                         A theta>=c_2 R^a.         (EJS7)

A structural fixed A and theta cannot support the EJC sequence as
such exact zero births. This is quantitative: the minimum necessary
source constant grows at least as R^a. It is not merely the statement
that one frozen tangent has an unfavorable sign.

For a nonzero classical birth error tending to zero, one must NOT
apply the exact-minimum derivative argument without its time control.
A very short initial transient can have a large derivative. EJS7 is
stated only with its exact-zero and future-nonnegativity premises.
The ordinary-time capacity test below does not require that shortcut.

## 3. A robust actual-history capacity test

For any of ZDH's actual source-preserving laws, define its genuine
nonnegative full physical convex work

    C_0(t,z)=g_0(t,z) int q(t,z,w)
                 Phi[g_0(t,z+D0w)/g_0(t,z)]nu(dw).

Fix g_*>0 and c_1>0. Let D_R be the set of actual live source states
for which g_0>=g_* and

    g_0(t,z+D0u)/g_0(t,z)<=exp(-c_1 R^a)
                     for a.e. u in the fixed interval J. (EJS8)

The EJC low source satisfies these receiver conditions with g_*=1.
For every actual source satisfying EJS8,

    Phi(g_0'/g_0)>=c_1 R^a-1,
    C_0(t,z)>=c_3 g_* R^a                         (EJS9)

for large R, because q>=ell and nu(J)>0. No occupation density,
receiver-label replacement, or conditioning on a rare event is used.

Integrate EJS9 on the same law and apply ZDH's complete convex-capacity
bound. In its fixed-alpha classical limit this gives

    limsup_j E int_0^(T wedge tau_j) 1_(D_R)(t,Z_t)dt
       <= {exp(A theta T)-1
                 +exp(A theta T-kappa s_alpha)}
                     /(c_3 g_* R^a).              (EJS10)

In particular, for fixed theta and theta T<=1, the ordinary-time
occupation is at most

    C theta T/R^a + C exp(-kappa s_alpha)/R^a.       (EJS11)

This statement is valid with the original actual receivers, full
source law and honest exit. At finite j one retains the exact
classical birth and residual terms from ZDH9 instead of their limits.
It remains a joint, source-weighted ordinary-time assertion; it is
not a claim about the value at one exceptional stopping-time trace.

Thus a positive fraction of a real time strip cannot consist of
the EJC low-height sender configuration as R tends to infinity while
the ZDH source constant stays fixed. An instantaneous frozen prior
does not by itself establish such a positive-duration configuration.

## 4. What this does and does not repair

EJC still refutes a generic combined `-C E/h` estimate from linked
feature and posterior algebra alone. EJS identifies a genuine native
cost which its bad family fails to keep structural at exact birth,
and which limits its time occupancy under the actual zero-birth law.

These facts do NOT yet prove the native current gate. EJS10 is an
unweighted ordinary-time source bound; the signed endpoint is an
output- and age-weighted quantity. A proof must still compare those
weights, or handle every possible bad current configuration using
the same actual history. No proportional-to-risk estimate or
endpoint absorption is inferred merely from the capacity bound.

The next concrete mathematical action is therefore to test whether
an actual signed-current deficit forces an EJS-type receiving
contrast on enough source mass, with the correct output/age weight.
That implication has not been proved here. It is a more precise
native obligation than attempting the generic fixed-clock estimate
which EJC excludes.
