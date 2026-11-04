# A power occupation bound from rare clock failures in every dimension

Date: 2026-11-04. Author: /root. Abbreviation: FCP.
Status: auxiliary theorem candidate; independent audit requested.
This strengthens FBN from asymptotic nonconcentration to one fixed
power bound plus O(epsilon^2) exceptional mass. It concerns the same
finite-activity models, not the unrestricted stable-like target.

Inputs: FBN, `root_finite_clock_block_nonconcentration.md`, frozen
`316f22e67ff9972e564def01900697857bfdecff`; and its explicit BMK input.
LCK/ACK/APK supply the preceding one-dimensional clock arguments.
The new operation is interpolation of exponentially small first-success
layers against their exponentially growing conditional density bounds.

## FCP1. Statement

Retain FBN1 and either its spatial hypotheses FBN2--3 or its phase
hypothesis FBN4. The constants, initial phase, exact kinetic identity,
ordinary-time compensator, and absence of any inter-flight velocity
noise are exactly as there. Let mu_epsilon be the actual occupation
on [0,1], projected to (t,x) in the spatial class and to (t,x,v) in
the phase class.

There exist structural q>1 and C<infinity such that

    mu_epsilon=eta_epsilon+r_epsilon dz dt,
    eta_epsilon>=0,       ||eta_epsilon||<=C epsilon^2,
    ||r_epsilon||_Lq<=C.                                  (FCP1)

The exponent q can be smaller than BMK's phase exponent p and smaller
than the projected exponent in FBN5. In particular, for every Borel E,

    mu_epsilon(E)<=C epsilon^2+C |E|^(1-1/q).               (FCP2)

The exceptional measure is defined by failure of all available integer
backward blocks; it is not identified with occupation before the second
jump. Its total mass, however, has the same order epsilon^2.

## FCP2. Good events at an integer block length

Fix an integer m>=1 and a target t>=m epsilon^2. Put

    tau=m epsilon^2,          s=t-tau.

In the spatial class let G_m(t) mean that every one of FBN3's d mark
sets is hit in (s,t]. In the phase class let G_m(t) mean that there
is an actual jump in both the first and the last quarter of (s,t].
No cap is imposed on the total count N in either event.

The conditional subchannel survival arguments in FBN3 give

    P(G_m(t)^c)<=C_0 exp(-c_0 m),                         (FCP3)

uniformly in the target t, the retained history, and epsilon. Here
c_0=lambda_0 in the spatial class and c_0=lambda_0/4 in the phase
class; the corresponding prefactors are d and 2. A bound larger than
one at small m is harmless.

We next prove that the actual occupation restricted to G_m has a
density a_(epsilon,m), with

    ||a_(epsilon,m)||_Lb<=C_1 exp(C_2 m).                  (FCP4)

In phase take b=p from BMK. In the spatial class take
b=[(d+2)p-d]/[2+d(p-1)] from FBN5. The constants C_1,C_2 are structural
and, crucially, independent of m and epsilon.

## FCP3. Phase kernel, with the exact factorial retained

Condition on the actual source phase and its past at time s. If G_m
occurs and N=n, then n>=2, the FIRST jump lies in the first quarter,
and the LAST jump lies in the last quarter. Thus their times differ
by at least tau/2. Use their two mark vectors as the variables mapping
to the endpoint (X_t,V_t). Their determinant is at least (tau/2)^d,
as in FBN13. All other marks are integrated over B_(R epsilon).

Unlike the deliberately coarse FBN14 bound, retain the volume
tau^n/n! of the ordered time simplex. The conditional endpoint
subdensity on {G_m,N=n} is at most

    C A^n epsilon^(-4d) m^(n-d)/n!,                     (FCP5)

where A is structural. It is supported in

    |x-X_s-tau V_s|<=n R epsilon tau,
    |v-V_s|<=n R epsilon.                               (FCP6)

These statements use only deterministic mark-density domination and
conditional successive-event domination; no independent mark law is
assigned to the accepted points.

Let h_0=C_*epsilon^2 be the same fixed BMK observation age used in FBN.
Its same-time physical source copy, transported by tau, has covariance
Q_tau from FBN17. Enlarge this covariance to

    D_(m,n)=B n^2 diag(
          epsilon^2(tau+h_0)^2 I_d, epsilon^2 I_d),       (FCP7)

with a fixed sufficiently large B. After conjugation by the indicated
diagonal widths, Q_tau has uniformly bounded operator norm for EVERY
tau>=0. Hence D_(m,n)-Q_tau is positive semidefinite for all m>=1,
n>=2. The enlargement is an additional independent Gaussian
convolution of the same observed source law, so it preserves its
integrated Lp bound.

On FCP6 the normalized Gaussian coordinates are bounded by R/sqrt(B).
The Gaussian density is therefore at least

    c n^(-2d) epsilon^(-4d)(m+C_*)^(-d).                 (FCP8)

Combining FCP5 and FCP8 bounds the actual {G_m,N=n} occupation by
the enlarged copied density times

    C n^(2d) A^n m^(n-d)(m+C_*)^d/n!.                   (FCP9)

The source time is s=t-tau. Time translation and restriction to
tau<t<1 do not increase the copied Lp norm. Summing the norms uses

    (m+C_*)^d/m^d<=C,
    sum_(n>=2) n^(2d)(A m)^n/n!
                   <=C(1+m)^(2d) exp(A m)
                   <=C exp(C_2 m).                     (FCP10)

The middle inequality follows, for example, by expanding n^(2d)
as a finite linear combination of falling factorials. This proves
FCP4 in phase. The Gaussian enlargement avoids an exponential loss
in n^2 from comparing a growing support to a fixed covariance.

## FCP4. Spatial kernel, with its remaining ordered times retained

In the spatial class, on {G_m,N=n} with n>=d, choose one mark from each
of the d sets by a deterministic rule on the mark sequence. Conditional
on those marks, the endpoint position has Jacobian at least
c epsilon^d with respect to the selected d jump times.

After this change of variables, the remaining n-d jump times still
occur in their original order. Their domain is a subset of an ordered
simplex of volume tau^(n-d)/(n-d)!. Ignoring additional constraints
from the eliminated times only enlarges that domain. Integrating the
fixed dominating mark measures gives the subdensity bound

    C M_0^n epsilon^(-3d) m^(n-d)/(n-d)!.                (FCP11)

If the selection is implemented by a partition over index tuples, an
additional factor at most n^d is safe; it only changes the polynomial
in the summation below. No estimate depends exponentially on n beyond
the displayed fixed-base factor.

The endpoint support is |x-X_s-tau V_s|<=n R epsilon tau. Its indicator
is bounded by

    C[n epsilon(tau+h_0)]^d

times a centered Gaussian with covariance
B n^2 epsilon^2(tau+h_0)^2 I_d. This covariance dominates the position
projection of Q_tau for a structural B. The resulting density is the
same projected BMK source observation followed by extra Gaussian noise.
Its integrated Lb norm is uniformly bounded, using FBN18 and convolution
contraction.

Multiplication of the volume factor by FCP11 and summation over n>=d
give an upper bound for the Lb norm by

    C(m+C_*)^d sum_(n>=d)
            n^K M_0^n m^(n-d)/(n-d)!
                 <=C exp(C_2 m),                        (FCP12)

for one fixed integer K depending on d. To check the last inequality,
put j=n-d, absorb M_0^d, and use the same polynomial Poisson-moment
sum as in FCP10. This proves FCP4 in the spatial class.

## FCP5. First-success layers have small mass and bounded power norm

For each target t, test the integer blocks m=1,...,floor(t/epsilon^2)
in increasing order. Let A_m(t) be the event that m is the first
successful block. The events are disjoint at this target time, although
the events G_m themselves need not be nested.

Let r_(epsilon,m) be the density of the occupation restricted to A_m.
Because A_m is a subset of G_m, FCP4 yields

    ||r_(epsilon,m)||_Lb<=C_1 exp(C_2 m).                 (FCP13)

For m>=2, A_m is also a subset of G_(m-1)^c. The shorter block exists
whenever the longer one exists, so FCP3 gives

    ||r_(epsilon,m)||_L1<=C_0 exp[-c_0(m-1)].             (FCP14)

For m=1 its mass is at most one. These are estimates of the actual
layer occupation; no new process or conditioned future rate path is
introduced.

Choose 0<theta<1 so small that

    theta C_2-(1-theta)c_0<0,
    1/q=(1-theta)+theta/b.                              (FCP15)

Since b>1, this gives q>1. Interpolation of FCP13 and FCP14 proves
||r_(epsilon,m)||_Lq<=C exp(-c m), uniformly in epsilon. Minkowski
and summation therefore give

    ||sum_m r_(epsilon,m)||_Lq<=C.                       (FCP16)

Only finitely many layers occur for each fixed epsilon, but the bound
uses the convergent infinite series and is uniform.

## FCP6. The failure remainder and conclusion

For t<epsilon^2, charge all occupation to eta_epsilon. Otherwise put
k=floor(t/epsilon^2). If none of the available blocks succeeds, then
G_k fails. By FCP3 its probability is at most C_0 exp(-c_0 k).
Thus the mass of the remaining positive occupation measure is at most

    epsilon^2+
    sum_(k>=1) epsilon^2 C_0 exp(-c_0 k)
                                            <=C epsilon^2. (FCP17)

All targets are now partitioned into first-success layers and this
failure remainder. Equations FCP16--17 prove FCP1, and Holder proves
FCP2. The rate bounds, determinant bounds, BMK exponent and interpolation
choice all depend only on the fixed stated class parameters.

## FCP7. Exact gain and exact limitation

This gives a fixed power occupation estimate in every dimension for
the finite-clock classes, including full phase for bounded annular
mark densities and spatial occupation for coordinate lattice clocks.
The one-dimensional LCK/APK proofs give a simpler literal pre-second-jump
remainder and can keep their stronger exponents.

The argument does not pass an annular ratio to zero: its rate and
determinant/density constants must remain structural. Infinitely many
additional smaller jumps destroy the exact endpoint formula used in
FCP5 and FCP11. Small path error is not domination on arbitrary Borel
sets. The new power bound is therefore a finite-activity result and
does not resolve the original uniform nonlocal Holder problem.
