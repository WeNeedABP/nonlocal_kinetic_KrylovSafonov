# A positive sum-entropy face does not by itself pay the Gaussian copy

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **DSK35**. Status: exact static same-prior countertest;
independent audit requested. No native-history or full completed-current
counterexample is asserted.

The root proposed testing whether the whole complementary PNS sum,
restricted to its nonnegative signed face, repairs the individual
NFK/BIF failures. The construction below shows that disjoint power
weights and N>=M alone do not suffice. The actual native source,
zero-birth history, or completed physical collision current must still
be used. The challenge agent independently reconstructed the rare
gray-cohort mechanism before this source was frozen.

## 1. Precise static assertion ruled out

Fix 0<p<1/2. Let mu be one finite source prior of mass M, let K be
the standard one-dimensional Gaussian observation, and let
0<=w_0,w_1<=1 have disjoint source supports. Define

    P=K mu,  a_i=K(w_i mu),  r_i=a_i/P,
    R_i=P r_i^p,  N=int(R_0+R_1),
    V=p(1-p)sum_i int R_i |partial_y log r_i|^2,
    J=sum_i int R_i KL(Q_i(y,.)||Q_*(y,.))dy.                  (D1)

The posteriors are the literal Gaussian source posteriors from the
same prior. We construct examples with N>M and V/J tending to
infinity. Thus no constant C_p can ensure V<=C_p J on this static
class, even restricted to N>=M. Adding C_p(M-N)_+ to the right
does not repair that assertion.

The result applies to literal power weights w_i=u_i^k with
u_0u_1=0 for any fixed k>=4: take the k-th roots at the source atoms.
The covariance is one; a final common spatial rescaling gives the
same scale-invariant obstruction in a fixed source box.

## 2. The rare gray cohort

Let phi denote the standard Gaussian density. Fix B in (0,1), and
for D tending to infinity set eta=exp(-D^2/2). The first source
cluster is

    mu_A=delta_0+eta delta_D,
    w_0(0)=1,  w_0(D)=B,  w_1=0 on this cluster.

Its observed densities are

    a(y)=phi(y),  c(y)=eta phi(y-D),
    P_A=a+c,  a_(0,A)=a+B c,
    theta(y)=c/P_A=logistic(D(y-D)),
    r_A=1-(1-B)theta.                                      (D2)

Since r_A^p>=r_A,

    0<=M_A-N_A=int P_A(1-r_A^p)
                                  <=int P_A(1-r_A)=(1-B)eta. (D3)

On I_D=[D,D+1/D], theta lies in the fixed compact interval
[1/2,e/(1+e)], P_A>=c_B eta, B<=r_A<=1, and

    |partial_y log r_A|
            =D(1-B)theta(1-theta)/r_A>=c_B D.                 (D4)

Thus this cluster has a copy-Fisher contribution at least c_(B,p)
eta D. Its small source mass does not make that contribution
bounded by a constant times eta.

## 3. A remote ambiguity reservoir makes the signed face positive

Consider the fixed two-atom probability prior
nu=(delta_(-1/2)+delta_(1/2))/2, with the left atom pure color zero
and the right atom pure color one. Write its observed PNS sum as
N_nu. At every output both Gaussian densities are positive and
the posterior lies strictly between zero and one. Therefore

    g_p:=N_nu-1
       =int P_nu[r^p+(1-r)^p-1]>0.                            (D5)

This is a finite constant depending only on p. Choose once and for
all rho>2(1-B)/g_p. Put R_D=D^2 and add the translated cluster

    mu_B=(rho eta/2)[delta_(R_D-1/2)+delta_(R_D+1/2)],

with those same pure opposite colors. The complete prior is
mu=mu_A+mu_B, of mass M=1+(1+rho)eta.

For nonnegative x_j,y_j, Holder gives

    (x_1+x_2)^(1-p)(y_1+y_2)^p
                     >=x_1^(1-p)y_1^p+x_2^(1-p)y_2^p.

Apply this separately to both observed colored densities. The PNS
sum is therefore superadditive under pooling these two clusters:
N>=N_A+N_B. Since N_B-M_B=rho eta g_p, D3 yields the EXACT bound

                   N-M>=(rho g_p-(1-B))eta>0.                 (D6)

No limiting decoupling claim is needed for this positive-face gate.
Both field weights still have disjoint source supports.

## 4. The complete native posterior KL is only O(eta)

For every source weight 0<=w<=1, the exact conditional identity is

    KL(Q_w||Q_*)=E_(Q_w)log w-log(a/P)<=-log(a/P).              (D7)

The scalar function r^p log(1/r)/(1-r) is bounded on (0,1).
Consequently the COMPLETE color-zero KL in D1 satisfies

    J_0<=C_p int P(1-r_0)
       =C_p int(1-w_0)dmu
       =C_p[(1-B)+rho/2]eta.                                 (D8)

This includes all output tails and all cross-cluster posteriors.
No approximate conditional law has been substituted.

For color one, w_1 is an indicator of the right reservoir atom.
Put q=p/2. The elementary bound r^p log(1/r)<=C_p r^q gives

    J_1<=C_p int P^(1-q)a_1^q,
    a_1=(rho eta/2)phi(y-R_D-1/2).                            (D9)

Using (P_A+P_B)^(1-q)<=P_A^(1-q)+P_B^(1-q), the reservoir term
is at most rho eta by Holder and its total masses. For the other
term use P_A^(1-q)<=phi(y)^(1-q)+eta^(1-q)phi(y-D)^(1-q).
The exact equal-variance Gaussian affinity

    int phi(y-x)^(1-q)phi(y-z)^qdy
                    =exp[-q(1-q)(x-z)^2/2]

then gives

    int P_A^(1-q)a_1^q
       <=(rho eta/2)^q {
          exp[-q(1-q)(R_D+1/2)^2/2]
          +eta^(1-q)exp[-q(1-q)(R_D+1/2-D)^2/2]}
       =o(eta).                                             (D10)

The last equality is literal: R_D=D^2, so the negative quartic
Gaussian exponent dominates the positive quadratic exponent from
eta^(q-1), with a fixed strictly positive coefficient for every
fixed p>0. Combining D8--10 proves

                              J<=C_(p,B,rho)eta.              (D11)

## 5. The Fisher lower bound survives the whole prior

On I_D from D4, the reservoir densities and their first derivatives
are bounded by

    C rho eta(1+R_D)
                           exp[-(R_D-D-2)^2/2].               (D12)

The main densities P_A and a_(0,A) are bounded below by constants
times eta there; their logarithmic derivatives have size O(D).
It follows directly from the quotient differentiation formula that

    r_0>=B/2,
    |partial_y log r_0-partial_y log r_A|=o(D)

uniformly on I_D. Thus R_0=P r_0^p>=c eta on an interval of length
1/D, and D4 proves for all sufficiently large D

                         V>=V_0>=c_(p,B)eta D.                (D13)

D6, D11 and D13 establish

                  N>M,       V/J>=c_(p,B,rho)D ->infinity.    (D14)

Dividing the entire source prior by M preserves N>=M after
normalization and leaves the ratio V/J unchanged. Scaling all
source positions by D^(-2) and the covariance by D^(-4) puts the
atoms in a fixed box and preserves the ratio Gamma V/J. Smooth
disjoint functions u_i with the prescribed k-th-root values exist
on neighborhoods of the four distinct atoms.

## 6. Scope of the obstruction

This countertest uses a positive gray value at one rare source and
an independent ambiguity reservoir. It does not satisfy a proved
native zero-birth history or the full actual completed FPC current.
The latter may have favorable receiving/convex production that a
copy-versus-static-KL inequality discards. No statement about that
full dynamic balance, or about the authoritative regularity target,
is refuted here.

What D14 rules out is the proposed purely static shortcut based
only on disjoint same-prior power weights, the whole PNS sum,
its nonnegative signed face, and its favorable native posterior KL.
The exact actual-law information must enter beyond those premises.
