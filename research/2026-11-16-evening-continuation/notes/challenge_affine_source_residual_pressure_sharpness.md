# Affine fitting does not remove the actual source-pressure tail

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: AFP26, version 1, frozen for independent audit.
Scope: the literal genuine product source of ONE actual full natural
law, a fixed positive future spatial reward gap, and one degenerate
immutable color. This is not an ordinary positive-age pressure
counterexample or a target refutation.

## 1. Exact source and theorem

Use RFP26 v2, blob f67e67480d9e9815382e05c13ab6a86faa0cd997,
with its same fixed original row q=1 and complete natural measure

    Q(v,w)nu_d(dw)
      =[g(v+w)/g(v)] |w|^(-d-sigma)dw,
    g=c<v>^(-d-sigma), eta=g^2/int g^2.

Fix parameters with

    P_*=d+2sigma>4.                                  (AFP1)

The actual ordinary law starts with one fixed compact spatial
probability and independent eta velocity. At t in J=[1/2,1] its
literal genuine product source is

    B_t(dx,dv)=mu_t^X(dx)eta(v)dv.

The source is produced by the fixed actual eta-reset channel.
Keep the SAME fixed-width positive raw-position Student observation
Y=X+Z as in RFP; its width does not decrease with D.

Let U_D be RFP's actual bounded backward harmonic field for the
remote spatial terminal reward Phi(X_2/D), or its fixed future
time-averaged spatial reward on [2,2.1]. The future gap is uniformly
positive and independent of D. The immutable bit is I=0.
All conclusions below hold for either reward convention.

At the source, V is independent of (X,Y), with symmetric law eta.
Write

    Sigma_eta=E_eta[V tensor V]=s_eta Id>0,
    u_D(y)=E_(B_t)[U_D|Y=y],
    c_D(y)=E_(B_t)[U_D V|Y=y],
    b_D(y)=Sigma_eta^(-1)c_D(y),
    F_D(y,v)=u_D(y)+b_D(y) dot v,
    e_D=U_D-F_D(Y,V).

This is the EXACT unpenalized conditional affine regression of the
live harmonic U_D under the actual source prior. In particular,
there is already a constant positive covariance floor at every
source output; no zero-ridge singularity is involved.

Define

    R_D^aff=E_(B_t) e_D^2,
    M_D^aff=E_(B_t)[e_D^2 |V|^2],
    D_D^aff=E_(B_t)[b_D(Y)^T Gamma_Q(V)b_D(Y)].

Then, uniformly for t in the fixed source strip and all large D,

    BOX:
    R_D^aff asymp D^(-P_*),
    M_D^aff asymp D^(2-P_*),
    0<=D_D^aff<=C D^(-P_*).                          (AFP2)

Consequently

    M_D^aff/[R_D^aff+D_D^aff] >= c D^2 -> infinity.   (AFP3)

Thus even exact affine fitting, constant source covariance, finite
fourth moments, a genuine source and a fixed-gap actual future
spatial reward do not imply

    M_D^aff <= C(R_D^aff+D_D^aff)

at that source. In particular they do not imply M_D^aff<=C R_D^aff.
No claim about instantaneous source Gamma_Q U_D is needed for this
statement.

## 2. Exact RFP inputs and compact-output coefficient bound

RFP proves, using the full natural ground likelihood and the sharp
NML product-born path tail, that

    delta_D(t):=E_(B_t) U_D asymp D^(-P_*),
    E_(B_t)[<V>^k U_D] <=C_k D^(k-P_*), 0<k<P_*.    (AFP4)

It also gives a fixed R_0, independent of t,D, such that the actual
parent has at least 3/4 mass in B_(R_0), and

    U_D(t,x,v)>=c

for x in B_(R_0) and v in a D-sized ball A_(D,t) at distance
comparable to D. That velocity ball has eta mass comparable to
D^(-P_*). For the averaged reward it is centered at
2D e_1/(2.05-t); for the terminal reward use 2D e_1/(2-t).
All constants and time gaps are fixed.

The raw output density m_t(y) is bounded below on y in B_1 because
the parent has that fixed compact mass and the Student kernel is
strictly positive there. Its boundedness and AFP4 with k=1 imply

    |c_D(y)|
       <=C E_(B_t)[|V| U_D]
       <=C D^(1-P_*),      y in B_1.                 (AFP5)

This is a COMPACT-OUTPUT bound, not an unjustified global posterior
bound. Since Sigma_eta is fixed,

    |b_D(y)|<=C D^(1-P_*),   y in B_1,

while RFP gives u_D(y)<=C D^(-P_*) there. Consequently, on
y in B_1 and v in A_(D,t),

    |F_D(y,v)|<=C[D^(-P_*)+D^(2-P_*)] ->0.           (AFP6)

As P_*>4, in particular P_*>2, the convergence is uniform on that
region. On the compact-parent/remote-receiver/output region of
RFP, e_D is therefore bounded below by a fixed positive constant
for all sufficiently large D.

## 3. Affine risk is still of the raw risk order

Integrate the preceding positive error over x in B_(R_0),
y in B_1 and v in A_(D,t). The observation kernel has a fixed
positive lower bound for these x,y, the parent mass is bounded
below, and the eta velocity mass is comparable to D^(-P_*).
Thus

    R_D^aff>=c D^(-P_*),
    M_D^aff>=c D^(2-P_*).                            (AFP7)

The affine subspace contains scalar output predictors, so projection
can only decrease raw conditional risk. In particular

    R_D^aff<=E U_D^2<=delta_D<=C D^(-P_*).             (AFP8)

This proves the first comparison in AFP2. The same argument does not
assume that b_D is small at remote outputs; it only uses the valid
compact-output estimate AFP5 for the lower bound.

## 4. Global coefficient and weighted-residual upper bounds

Conditional Schur/projection gives

    b_D^T Sigma_eta b_D <=Var(U_D|Y).

Since Sigma_eta has a fixed positive minimum eigenvalue,

    int m_t(y)|b_D(y)|^2dy
       <=C int m_t Var(U_D|Y)
       <=C delta_D.                                 (AFP9)

Also int m_t u_D^2<=E U_D^2<=delta_D.
These GLOBAL integrated estimates require no pointwise upper
bound for c_D at every output.

Use e_D=U_D-u_D-b_D.V and the elementary three-term square bound.
Because V is independent of Y under the literal product source,

    M_D^aff
       <=3 E[U_D^2|V|^2]
          +3 E_eta|V|^2 int m_t u_D^2
          +3 E_eta|V|^4 int m_t |b_D|^2.             (AFP10)

The first term is at most C D^(2-P_*) by U_D<=1 and AFP4 with k=2.
The second is O(delta_D). The third is also O(delta_D), because
P_*>4 makes the eta fourth moment FINITE and AFP9 applies.
Together with AFP7, this proves the second comparison in AFP2.

This is a finite-pressure example. It does not rely on an infinite
fourth or fifth moment, and it does not move a truncation boundary.

## 5. The retained affine collision damping is smaller

The exact full-natural bound from BCV/NVR is

    tr Gamma_Q(V)(v) <=C<V>^2.

Use it with the actual q=1 generator at the source. Product
independence and AFP9 give

    D_D^aff
       <=C E_(B_t)[|b_D(Y)|^2<V>^2]
       =C E_eta<V>^2 int m_t |b_D|^2
       <=C delta_D.                                 (AFP11)

Every physical mark and the canonical natural convention are retained.
This term is precisely the nonnegative affine velocity-square damping
that appears with a favorable negative sign in the ZAF physical
collision estimate, evaluated here under the LITERAL source prior.
Its upper bound is sufficient for AFP3; no lower bound is required.

The ordinary/current law in ZAF is generally different from this
source law. AFP11 therefore does NOT show that the ordinary pressure
current cannot use its actual dynamics or correlations with that
damping. It excludes only the stated generic source-prior inequality.

## 6. Native scope and exact remaining obligation

RFP already proves vanishing ordinary and source-future bracket work
for these actual fixed-gap rewards, including permitted fixed count
weights. The color I=0 is degenerate. There is no nondegenerate
two-color coarse face, and no claim that native fine fidelity alone
provides all missing premises of a communication counterexample.

The source uses actual parent X and a true eta receiver at the
receiving instant. After a positive continuation, conditioning on
X may reveal velocity and change all these pressure comparisons.
This note does not transfer its product identities to that evolved
ordinary prior. The observation is raw Euclidean X with one fixed
positive width, not a wrapped or altered observation.

The construction also does not bound instantaneous receiving
Gamma_Q U_D. No such bound is assumed or needed. In particular a
different estimate using a paid instantaneous source energy is not
addressed by AFP3.

What is rigorously ruled out is a linear upper pressure payment by
the affine risk and its velocity-square damping from the listed
source-level premises alone. The target-facing task remains to use
the actual ordinary harmonic chronology or its two-color structure
to control the signed residual-pressure current.

Provenance:
- RFP26 v2 f67e67480d9e9815382e05c13ab6a86faa0cd997:
  the complete same-row fixed-gap spatial reward/source construction.
- NML v2 4e3c82f3e99140dcb5623cce6f500514d923e758:
  sharp actual path tails and exact eta moment range.
- NVR26 9076534d2c74641282dcd294fae3d4d1a6f0c625 and
  ZAF26 v2 d2c5c15fb8a85feff665ae64adb598835bb55ad9:
  exact affine regression, full natural Gamma_V and the retained
  physical damping. No ordinary source-current conclusion is imported.

Root proposed checking the affine residual of the frozen RFP family.
The compact-output coefficient estimate, global Schur upper bound
and the same-source damping comparison are written in full above.

Storage: unattached GitHub blob during local execution-server failure.
Parent owns publication. Fixed deadline: 2026-11-17 05:39:07 UTC.
