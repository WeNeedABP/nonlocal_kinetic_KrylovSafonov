# A full-mark boundary test for the signed Euler reservoir

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **SBE28**, version 2.
Version 2 explicitly scopes the result to the complete first-variation
current and its full-annulus limit. A literal nonlinear right derivative
under the untruncated stable flow is not asserted without an additional
combined-remainder or uniform-integrability argument.
Status: exact one-time obstruction to an instantaneous invariant-cone
FIRST-VARIATION current for SER28. The actual original raw equation,
moving Euler gradient and complete covariance derivative are retained.
It is NOT a native fixed-future-strip counterexample.

## 1. The signed functional at its zero boundary

Use SER28's degree-one entropy and signed reservoir

    R(P)=P_sum^(1-2p)(P0 P1)^p,
    beta_i(P)=partial_i R(P),
    S(P,N)=R(P)-(1/p)sum_i beta_i(P)N_i.

If the actual reservoir feature is J=p at every occupied source,
then N_i=pP_i and S=0 pointwise. This is a state on the proposed
signed positivity boundary.

The complete first variation there is

    dS=beta dot dP-(1/p)beta dot dN.                 (SBE1)

Indeed the additional moving-gradient term is

    -(1/p)(d beta) dot N=-(d beta) dot P=0,

because R is degree one and D2R(P)P=0. Thus freezing beta only
for the first-variation computation at this particular state is
EXACT; it does not discard an optimizer derivative.

Moreover N(Gamma)=pP(Gamma) for every covariance when the source
labels are held fixed at this snapshot. Therefore

    S(Gamma)=0 for EVERY positive Gamma,             (SBE2)

and the entire Gaussian-copy derivative vanishes in every
covariance direction.

## 2. Two genuine Gaussian source phases

Take one spatial and one velocity variable, covariance Gamma=Id,
two source atoms z0=-d and z1=d with masses 1/2 and immutable
colors zero and one. Choose both components of d nonzero, and
orient the physical velocity injection L so

    a=d dot L>0.

The spatial slices are distinct. Use p=1/2. The actual color
densities are P0=g(y+d)/2 and P1=g(y-d)/2, hence

    beta0(y)=(1/2)exp(d dot y),
    beta1(y)=(1/2)exp(-d dot y).

Their Gaussian backprojections are

    G0(z)=(1/2)exp(d dot z+|d|^2/2),
    G1(z)=(1/2)exp(-d dot z+|d|^2/2).

At the two occupied sources these have the same value

    G0(z0)=G1(z1)=E,
    E=int R(P)dy=(1/2)exp(-|d|^2/2)>0.              (SBE3)

Along a blue receiving mark h,

    G0(z0+Lh)/E=exp(xi), xi=a h.

The red receiving formula is reflected.

## 3. A bounded native coordinate and its actual deficit profile

Fix eta in (0,1) and theta=1/2. Write d_def=1-u for the correct
native coordinate. Set its source value to

    d0=eta/4, u_source=1-eta/4,

so that J_source=(d0/eta)^(1/2)=1/2=p.

For every blue receiving mark declare

    x(xi)=exp(2xi)[cosh(xi)/cosh(2xi)]^2,
    d_def(z0+Lh)=d0 x(xi),
    u(z0+Lh)=1-d0 x(xi).                             (SBE4)

Use x(-xi) on the red slice. These profiles are smooth and
declared for all marks before output integration. They satisfy

    x(xi)>0,
    x(xi)+x(-xi)=1+sech(2xi)<=2.                    (SBE5)

Consequently 0<d_def<=eta/2<eta and 1-eta/2<=u<1 at
every actual receiving point on either occupied slice.
There is NO near-cap or gray stop in this test.

The full stable compensated deficit curvature is

    D(xi)=x(xi)+x(-xi)-2=-(1-sech(2xi)).             (SBE6)

It is strictly negative for xi nonzero, quadratic at zero and
bounded on the full tails. Hence, for 0<sigma<2,

    I_sigma(a)=int [1-sech(2a h)]|h|^(-1-sigma)dh
               =a^sigma I_sigma(1) in (0,infinity). (SBE7)

## 4. Every even auxiliary physical current is exactly zero

At this snapshot, SBE1 identifies the old supporting cost of a
blue receiver as

    Phi(h)=G0(z0+Lh)[1-J_receiver/p].

Since J_receiver/p=sqrt(x(xi)), direct substitution gives

    Phi(h)/E
       =exp(xi)-exp(2xi)cosh(xi)/cosh(2xi)
       =-sinh(xi)/cosh(2xi).                        (SBE8)

This is an odd bounded smooth function of h, and it decays on
both full tails. Its source value is zero. Thus for every
positive increment-even auxiliary row q(z0,h),

    Phi(h)+Phi(-h)-2Phi(0)=0

for EVERY mark. The red source has the same paired identity.
Therefore the complete paired physical contribution to dS
is identically zero, independent of the magnitude or choice
of q. Every bounded even row is legitimate in the complete
stable paired formulation. At small marks the linear terms
are compensated and the paired expression is exactly zero;
no nonintegrable uncompensated first difference is used.

This construction keeps the actual receiver and the true
negative reservoir term. Neither an exit nor a positive-part
replacement occurs.

## 5. The original raw material term points out of the cone

Choose a fixed constant original row k>0 and give the RAW
correct coordinate its genuine original material jet

    T u=-L_k u,

equivalently T d_def=-L_k d_def. At the occupied source,

    T d_def=-(k d0/2)int D(a h)nu(dh)
             =(k d0/2) I_sigma(a)>0.

The actual reservoir time derivative is obtained by the chain
rule in the raw coordinate:

    T J=(theta p/d0) T d_def.

It is not replaced by -L_k J. The genuine concavity birth is
already included in the receiving cost through J_receiver.

Using SBE1 and the source masses summing to one, the complete
signed current is therefore

    J_S=-(1/p)E T J
        =-(k theta/2)E I_sigma(a)
        =-(k/4)E I_sigma(a)<0.                       (SBE9)

The full physical contribution is zero by SBE8, and the full
covariance contribution is zero by SBE2. Thus no instantaneous bound
for this complete first-variation current of the form

    J_S+copy >= -c_s S

can hold for this whole class of snapshots, regardless of a
finite clock c_s or a covariance choice.

The exact analytic meaning is as follows. First restrict the physical
mark integral to any finite annulus, combine the two terms of SBE1
BEFORE integrating, and use the full original material jet. Its
physical contribution is zero on every such annulus. The material
integral is absolutely convergent, so the annular first-variation
currents converge to SBE9 as the entire stable row is restored.
The combined source test SBE8 is bounded and has a legal paired
generator. Separate uncombined derivatives of R and beta dot N can
have infinite stable-tail contributions at this Gaussian snapshot,
because beta itself grows exponentially. Identifying SBE9 with a
literal nonlinear right derivative of S along an untruncated phase
flow would additionally require a combined remainder or uniform-
integrability argument. Such an argument is not supplied here.

## 6. Sourcewise native strict curvature is compatible

The u curvature is the negative of the deficit curvature:

    Delta_h^2 u=d0[1-sech(2a h)]>=0.

Choose a fixed auxiliary row q_high>k. Then at the occupied
source,

    (T+L_q)u=(q_high-k)(d0/2) I_sigma(a)
             =(q_high-k) A_u>=0,                    (SBE10)

where A_u=(1/2)int |Delta_h^2 u|nu.
Thus the native submartingale and strict absolute-curvature
condition can both hold at the source of this obstruction.

For completeness, the actual J is concave in the deficit
and has a nonpositive native drift under this row. No
favorable native concavity remainder is deleted to obtain
SBE9. Its positive contribution after subtracting J is
offset by the genuine phase/label mixed current.

## 7. Common-field realization and essential limitations

On the two distinct spatial slices, use the profiles SBE4 as
the correct bounded own coordinate, and set the opposite
coordinate to zero. Multiplying by a small raw cap allows
the two slices to be realized as the lower and upper shifted
hinges of one smooth raw W. Interpolate through the central
range between the slices, and assign the source time jets
consistent with the same original constant row k.

At every finite receiver the deficit is strictly positive;
one may work first in a finite box and keep the full stable
tail before taking a localization limit. The unlocalized
profiles and the complete paired costs above are bounded
where required, so the mathematical full-mark calculation
itself needs no tail deletion.

This test has J_source=p at ALL occupied sources. It therefore
does NOT satisfy the small initial reservoir condition J<<p
needed for SER's positive coarse face, and it does not
construct a bounded original-PDE solution on a fixed future
strip. It is not a counterexample to the research target.

What it excludes is a specific shortcut: the signed cone
S>=0 plus a sourcewise bounded-coordinate/strict-curvature
condition does not imply an inward complete first-variation current.
A successful native proof must use the additional initial
smallness and genuine future history, or another stronger
structure. The moving-beta and covariance terms do not
remove this particular test.

## 8. General finite-edge origin

The explicit profile is the theta=p=1/2 instance of an exact
finite-edge minimization. For any positive G_plus,G_minus,
minimize x_plus+x_minus over x_plus,x_minus>=0 subject to

    G_plus x_plus^theta+G_minus x_minus^theta
                                      =G_plus+G_minus.

The minimizer has

    x_plus/x_minus=(G_plus/G_minus)^(1/(1-theta)),
    x_plus+x_minus<=2,

with strict inequality unless G_plus=G_minus. The candidate
x_plus=x_minus=1 proves the upper bound, and strict concavity
gives strictness. Each minimizing coordinate is therefore
at most two. This is precisely the constraint that makes
the signed paired receiving cost zero while its original
deficit tangent is adverse.

The explicit hyperbolic formulas above additionally verify
the complete stable integrability and common Gaussian
population without relying on an abstract finite-edge
counterconfiguration.

## Sources and provenance

SER28 v1, notes/material_signed_euler_reservoir_and_true_receivers.md,
blob 45f9b6d416c4bb2c961f6db35cb2b7f3188280c6, defines the
signed Euler reservoir and its proved finite-receiving scope.
DCS28 v2, blob a28ecbb34671788a92c89e0d0691d40242f7cd9b,
retains the actual continued phase and stopped-label convention;
no stop is triggered in the present snapshot.

All formulas of the test are derived here. /root/material_time
independently checked the moving-gradient cancellation before
freezing. The authoritative target remains unresolved.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
