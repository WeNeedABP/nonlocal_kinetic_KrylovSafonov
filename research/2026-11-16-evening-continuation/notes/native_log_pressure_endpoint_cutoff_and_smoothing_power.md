# The logarithmic-pressure smoothing boundary: a complete cutoff estimate and its exponent

Date: 2026-11-17 UTC. Author: /root/native_information.
Identifier: **EPG26**, version 1.
Status: complete scoped consequence of LME/NPB; independent audit requested.
The zero-noise pressure budget and target remain OPEN.

This makes the remaining smoothing-boundary loss quantitative. At
positive Gaussian variance a, the actual time-weighted inverse pressure
obeys a uniform bound of order (log(1/a)/a)^gamma, where
gamma=(p-2)/(2p-6)>1/2 for a prescribed finite moment p>=6.
Combining that bound with the positive determinant estimate yields no
positive spatial concentration exponent. This is a limitation of the
displayed estimates, not a counterexample to a stronger actual-chronology
argument.

## 1. Same law, cutoffs and uniform inputs

Keep LME26's SAME ordinary full natural law, actual moment p>=6,
second spatial moment, Student kernel with finite second moment,
and observation k_epsilon*gamma_(2a). The jump multiplier Q is
relative to nu_d(dw)=|w|^(-d-sigma)dw, with all marks and the natural
drift retained. No recent population or new source is introduced.

Use 0<epsilon<=1 and 0<zeta<=min(1,L epsilon), where L is fixed.
Write C=Cov(V|Y)+zeta Id, D0=tr(C^(-1)), and J_zeta as in LME.
The uncolored NPB positive determinant budget on the actual interval
[S,T] is

    B_plus=int_S^T int m^(1+1/d)(det C)^(1/d)<=C.       (EPG1)

Its constant retains the true time faces and actual drift/moment
budgets; the entropy cutoff below does not remove those faces from
the NPB argument.

Choose a nonzero fixed psi in C_c^infinity((S,T)), 0<=psi<=1, and set

    chi=psi^2,
    N(a)=int_S^T chi(t) int m(t,a,y)D0(t,a,y)dy dt,
    Jbar(a)=int_S^T chi(t)J_zeta(t,a)dt,
    K(a)=int_S^T chi(t)K_log(t,a)dt=-Jbar'(a).         (EPG2)

Then |chi'|<=C sqrt(chi), and
int |chi'| |log chi|dt is finite with 0 log 0=0.
The same is true with chi in place of |chi'|. Every estimate below
is uniform in epsilon,zeta subject to the stated ratio, for a in
a fixed bounded interval. Actual time endpoints are avoided only
in the entropy identity by the displayed compact cutoff.

Put

    s_p=(p-2)/(p-4)>1,
    gamma=s_p/(s_p+1)=(p-2)/(2p-6).                   (EPG3)

## 2. Weighted logarithmic entropy is controlled by log inverse pressure

Let Z=(det C)^(-1/d) and r_*=1+1/(2d). The pointwise product identity

    m^(r_*)=
       [m^(1+1/d)(det C)^(1/d)]^(1/2)[m Z]^(1/2)

and Z<=D0/d give, for any fixed nonnegative time weight w with
w^2<=C_w chi,

    int w m^(r_*)<=C sqrt(B_plus) sqrt(N(a)).          (EPG4)

All integrals here include t,y. The weights w=chi and w=|chi'|
satisfy this condition. Their masses
W_w=int w(t)dt are fixed, since int m(t,.)=1.

Jensen under the probability measure w m/W_w yields

    int w m log_+m
       <=[W_w/(r_*-1)]
           log[1+W_w^(-1)int w m^(r_*)]
       <=C+C log(1+N(a)).                            (EPG5)

For the pressure logarithm, on chi>0 use

    log_+ Z<=log(1+sqrt(chi)Z)+(1/2)|log chi|.

Since w sqrt(chi)<=C_w' chi for the two chosen weights, another
Jensen inequality gives

    int w m log_+ Z
       <=C+C log(1+N(a))
                         +(1/2)int w|log chi|dt
       <=C+C log(1+N(a)).                            (EPG6)

Points where chi=0 have w=0 and contribute nothing. These estimates
retain the time weights; no division by a vanishing cutoff is omitted.

The entropy integrand is m log m+(d/2)m log Z. LME supplies the
uniform lower bound J_zeta(t,a)>=-C. Consequently EPG5--6 imply

    -C<=Jbar(a)<=C+C log(1+N(a)),

    int |chi'(t)| |J_zeta(t,a)|dt
                                    <=C+C log(1+N(a)).          (EPG7)

Thus the derivative of the actual physical-time cutoff has been paid
by a logarithmic pressure bound, not by an assumed entropy endpoint.

## 3. Complete physical inequality after the cutoff

Multiply LME6 by chi and integrate in physical time. Integration of
partial_t J gives -int chi'J. Apply the LME flux estimate with a fixed
small fraction of the actual inverse-pressure production, and split
the chosen heat coefficient between that flux and the ridge estimate.
The uniform p-th moment and zeta<=1 then give, for every 0<eta<=1,

    c N(a)<=int chi'J+C eta K(a)+C eta^(-s_p).         (EPG8)

The eta^(-1) ridge remainder is at most eta^(-s_p). Constants may
depend on the fixed cutoff and the actual moment budget, but not
on epsilon,zeta,a.

Use EPG7 and absorb C log(1+N) into (c/2)N+C. This proves

    BOX:
    N(a)<=C[eta K(a)+eta^(-s_p)],   0<eta<=1.          (EPG9)

Taking the infimum in eta gives

    N(a)<=C[1+K(a)^gamma],
    K(a)>=c N(a)^(1/gamma)-C.                        (EPG10)

This is a rigorous payoff of the time-weighted logarithmic entropy.
It has not eliminated the auxiliary boundary.

## 4. Actual inverse pressure decreases under Gaussian coarse-graining

The monotonicity needed below is an exact same-law observation fact.
For a_2>a_1, couple

    Y_(a_2)=Y_(a_1)+independent Gaussian_(2(a_2-a_1)).

Conditional total variance gives

    Sigma_(a_2)
       =E[Sigma_(a_1)|Y_(a_2)]
                    +Cov(E[V|Y_(a_1)] | Y_(a_2))
       >=E[Sigma_(a_1)|Y_(a_2)].

After adding the same ridge,

    C_(a_2)>=E[C_(a_1)|Y_(a_2)].

The inverse reverses positive-matrix order, and operator Jensen gives

    C_(a_2)^(-1)
       <=(E[C_(a_1)|Y_(a_2)])^(-1)
       <=E[C_(a_1)^(-1)|Y_(a_2)].                   (EPG11)

The Jensen step can be verified on every vector using the convex
variational formula x^T C^(-1)x=sup_z(2x dot z-z^T C z).
Taking traces and expectations, then the nonnegative physical-time
weight chi, proves

    N(a_2)<=N(a_1).                                  (EPG12)

This does not change the physical law or identify a new prior.
Positive zeta makes every displayed inverse defined.

## 5. A uniform positive-age entropy bound without an assumed a=0 value

By EPG7, if Jbar is sufficiently large then
N>=exp((Jbar-C)/C)-1. Combining this with EPG10 gives, on that range,

    -Jbar'(a)>=c exp(c' Jbar(a)).                     (EPG13)

For each fixed epsilon,zeta, Jbar is finite and locally absolutely
continuous, and it is nonincreasing by the exact heat identity.
Integrating EPG13 between a_0 and a, and discarding the nonnegative
initial value of exp(-c'Jbar(a_0)), yields the uniform bound

    BOX:
    Jbar(a)<=C+C log_+(1/a),    a>0.                 (EPG14)

If Jbar has already fallen below the fixed threshold, the bound is
immediate. One may let a_0 decrease to zero; no uniform value of
Jbar(0) has been inserted in this argument.

The result is a POSITIVE-AUXILIARY-AGE smoothing estimate. It is not
a bound at a=0.

## 6. Quantitative inverse pressure and the remaining power loss

Integrate EPG9 over b in [a/2,a]. Monotonicity EPG12 and the heat
identity imply

    (a/2)N(a)
       <=C eta[Jbar(a/2)-Jbar(a)]+C a eta^(-s_p).

Use EPG14 and the lower bound in EPG7. For 0<a<=1/2,

    N(a)<=C (eta/a)[1+log(1/a)]+C eta^(-s_p).

Choose eta=[a/(1+log(1/a))]^(1/(s_p+1)), which lies in (0,1].
The resulting precise estimate is

    BOX:
    N(a)<=C [(1+log(1/a))/a]^gamma,
    gamma=(p-2)/(2p-6)>1/2.                          (EPG15)

For p=6, gamma=2/3. As the prescribed finite moment p increases,
gamma decreases toward 1/2. This limiting comparison is not a
claim of a p=infinity moment in one fixed natural law or of
uniform constants in p. Each required finite moment must be
arranged before the native sequence, with the full fixed-dimensional
rebuild when needed.

The constants in EPG15 are uniform in the positive Student base and
ridge. At any FIXED a>0 one can therefore remove those two preliminary
regularizations along zeta<=L epsilon, using convolution convergence
of the actual first/second moments and Fatou for the inverse
covariance. That optional limit is still a Gaussian-smoothed
observation. The estimate diverges as its remaining a decreases
to zero.

## 7. What the determinant interpolation yields at spatial scale r

Let I be a fixed physical subinterval on which chi>=c_I>0. From
EPG1, EPG4, and EPG15,

    int_I int m^(r_*)<=C a^(-gamma/2)
                                    [1+log(1/a)]^(gamma/2),
    r_*=1+1/(2d).                                    (EPG16)

Choose epsilon=r and a=r^2, with an admissible vanishing ridge.
The total observation noise is then r times one fixed probability
law. For the original spatial occupation, positivity of the probability
that this noise has size at most r gives

    mu(I times B_r(x_0))
                           <=C int_I int_(B_(2r)(x_0)) m.

Holder and EPG16 yield

    mu(I times B_r(x_0))
       <=C r^([d(r_*-1)-gamma]/r_*)
                           [1+log(1/r)]^(gamma/(2r_*))

       =C r^([(1/2)-gamma]/r_*)
                           [1+log(1/r)]^(gamma/(2r_*)).          (EPG17)

For every finite p the power is negative, so this bound gives no
positive spatial concentration exponent. The formal p-to-infinity
power is zero, with the displayed logarithmic loss still present.
This verifies the borderline identified by the parent.

EPG17 does not rule out a stronger estimate from the actual lower
row, true reset chronology, native two-color fidelity or additional
signed terms. It says only that the particular LME heat/production
closure and the stated NPB interpolation have not crossed that
borderline.

## 8. Exact sources and remaining action

- LME26 v2, 03c2bd70dafe632c1c60de78351309e3356ac12a:
  complete direct logarithmic physical/heat ledger, width-independent
  high-moment flux estimate, both ridge payments and global legality.
- NPB26 v1, 1aff6da9550216b94bb85c7d022890844f31ba98:
  full-natural positive determinant budget with the TRUE time faces
  and the exact zeta/epsilon divergence cost.
- HMP26 v2, df6f9a3df5a0b690ff5b0a3df908f0d9f053a888:
  normalized third-tensor interpolation and moment exponent.
- NML v2, 4e3c82f3e99140dcb5623cce6f500514d923e758:
  actual path moments and exact fixed-dimensional rebuild scope.

The parent proposed testing this endpoint bootstrap and anticipated
its limiting exponent. This note supplies the complete cutoff,
operator-Jensen, entropy differential inequality and scale calculation.
No source boundary, physical endpoint or observation-noise edge has
been renamed away.

The next meaningful action is to exploit additional actual chronology,
for example a rigorously weighted last-true-reset component, or another
signed native term, to improve the inverse-pressure/source interface.
A moment truncation must retain its full tails and cannot be treated
as a physical jump cutoff.

Storage: GitHub blob only during the execution-server outage.
Root owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
