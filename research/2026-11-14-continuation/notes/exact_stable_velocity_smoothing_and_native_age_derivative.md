# Exact stable velocity smoothing and a paid native age derivative

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **SVS**, version 1.
Status: positive auxiliary theorem with self-contained kernel bounds;
independent audit requested. Full kinetic reference occupation remains open.

This extends VSC/VSR from explicit Student kernels to the EXACT isotropic
stable velocity semigroup at every 0<sigma<2. In particular it applies
to MSO's actual reference velocity marginal. The reference-age derivative
of the regularized SAME field is also paid at original senders, with no
inverse-age cost.

## 1. Kernel conventions and a Gaussian bound

Let

    L_0 phi=(1/2)int delta_w^2 phi |w|^(-d-sigma)dw,
    P_a=exp(a L_0),     a>0,

and let p_a be its probability density. For a frozen original even
row |q_v(w)|<=Lambda, write L_(q_v) for the corresponding full paired
generator. Signed q_v are allowed in the auxiliary bounds.

For a centered Gaussian velocity kernel G_r(y)=(4pi r)^(-d/2)
exp(-|y|^2/(4r)), one has

    |L_(q_v)G_r(y)|<=C |y|^(-d-sigma),       y!=0, r>0,     (SVS1)
    ||L_(q_v)G_r||_1<=C r^(-sigma/2).                     (SVS2)

The constants are uniform in r and the frozen row. Here is the
pointwise argument. Put l=sqrt(r). On |y|<=2l, split marks at l
and use the Gaussian sup norm and second-derivative sup norm to
obtain C l^(-d-sigma). On |y|>2l, split at |w|=|y|/2. The paired
inner part is bounded using

    |D^2G_r(z)|<=C l^sigma |y|^(-d-sigma-2)
                                           (|z-y|<=|y|/2),

which follows from exponential Gaussian decay. Its contribution is
at most C l^sigma |y|^(-d-2sigma). The outer incoming term is at
most C |y|^(-d-sigma) int G_r, and the outgoing term is no larger.
This proves SVS1. For SVS2 use
||delta_w^2G_r||_1<=C min(|w|^2/r,1) and integrate all marks.

## 2. Positive subordination, constructed explicitly

Put beta=sigma/2 in (0,1). There is a positive constant c_(d,sigma)
such that the Fourier symbol of L_0 is
-c_(d,sigma)|xi|^sigma. The elementary identity

    lambda^beta=C_beta int_0^infinity
                    (1-exp(-lambda r))r^(-1-beta)dr

follows by scaling and one integration by parts. Therefore a Poisson
positive-jump process S_a with Levy measure a constant times
r^(-1-beta)dr has Laplace transform

    E exp(-lambda S_a)=exp[-a c_(d,sigma)lambda^beta].       (SVS3)

Its finite small-jump sum is justified by int_0^1 r r^(-1-beta)dr
<infinity, and its large-jump count is finite on bounded time intervals.
The Poisson exponential formula first at a positive cutoff and then
monotone convergence prove SVS3. Thus no density formula for S_a is
being assumed.

Gaussian subordination now gives the exact stable density

    p_a(y)=E G_(S_a)(y).                                  (SVS4)

The Fourier transform is exp[-a c_(d,sigma)|xi|^sigma], as required.
For every m>0,

    E S_a^(-m)
       =1/Gamma(m) int_0^infinity
                 lambda^(m-1)exp[-a c_(d,sigma)lambda^beta]d lambda
       =C_m a^(-m/beta)<infinity.                         (SVS5)

The first equality follows by the positive integral formula for s^(-m)
and Tonelli. In particular p_a is positive and smooth, and averaging
Gaussian derivatives is legitimate at every fixed a>0.

## 3. Exact stable frozen-row generator bound

Define

    H_(a,v)=L_(q_v)p_a.

SVS2 and SVS5 with m=sigma/2 justify the full L1 interchange

    H_(a,v)=E[L_(q_v)G_(S_a)],
    ||H_(a,v)||_1<=C/a.                                  (SVS6)

Its pointwise representative satisfies, by SVS1,

    |H_(a,v)(y)|<=C |y|^(-d-sigma),       y!=0,             (SVS7)

UNIFORMLY in the reference age a. It is even and has integral zero.
No coefficient derivative enters: q_v remains the same frozen even
mark function throughout the Gaussian mixture.

For the coefficient-one row, the semigroup identity gives
partial_a p_a=L_0p_a. At each y!=0, p_a(y)->0 as a decreases to zero.
Indeed S_a->0 in probability by SVS3; G_r(y) is bounded as a function
of r>0 for fixed nonzero y and tends to zero as r->0. Thus bounded
convergence in probability applies to SVS4. Integrating SVS7 in a
therefore yields the full off-origin receiving bound

    0<=p_a(y)<=C a |y|^(-d-sigma).                        (SVS8)

The derivative identity can be checked by the absolutely convergent
Fourier integral at every positive a. Its off-origin integral down to
zero is justified by the already established uniform bound SVS7.

SVS7--8 are precisely the two kernel inputs needed in VSC. They
were obtained without citing a variable-coefficient or kinetic
heat-kernel estimate.

## 4. Relative derivative bounds for the positive stable kernel

The positive-kernel derivative argument of VSR also applies to p_a.
For completeness its needed relative estimate is proved here:

    |D^k p_a(y)|<=C_k a^(-k/sigma)p_a(y),   k>=1.          (SVS9)

First, SVS3 implies the elementary subordinator tail bound

    P(S_a>r)
       <=[1-E exp(-S_a/r)]/(1-exp(-1))
       <=C a r^(-beta).                                  (SVS10)

Gaussian derivatives are bounded by
C_k r^(-(d+k)/2)exp[-|y|^2/(C_k r)]. For y!=0 set
f_y(r)=r^(-(d+k)/2)exp[-|y|^2/(C_k r)]. Since f_y(0)=0,
Fubini applied to its positive and negative derivative parts gives

    E f_y(S_a)<=int_0^infinity |f_y'(r)|P(S_a>r)dr
                <=C_k a |y|^(-d-k-sigma).                (SVS11)

Both derivative parts are integrable; scaling r=|y|^2 u checks the
last inequality. On the other hand, SVS5 gives the global bound
C_k a^(-(d+k)/sigma). Hence

    |D^k p_a(y)|<=C_k min(a^(-(d+k)/sigma),
                                    a |y|^(-d-k-sigma)).  (SVS12)

A matching elementary LOWER bound for p_a is

    p_a(y)>=c a (a^(1/sigma)+|y|)^(-d-sigma).              (SVS13)

It is enough by scaling to prove this at a=1. Positivity and
continuity of the Gaussian mixture give a positive minimum on each
fixed compact y ball. For large R=|y|^2, split the subordinator jumps
at R. With probability at least c R^(-beta), there is exactly one
jump in [R,2R], no other jump greater than R, and the sum of jumps
below R is at most R. The last event has probability at least one
half for all sufficiently large R by Markov's inequality, since that
small-jump sum has expectation C R^(1-beta); it is independent of
the larger jumps. On this event S_1 lies in [R,3R], and
G_(S_1)(y)>=c R^(-d/2). This proves the required far lower bound.
The compact case covers the remaining bounded R interval.
Scaling follows directly from SVS3/4.

Divide SVS12 by SVS13, separately for |y|<=a^(1/sigma) and its
complement, to obtain SVS9. This is an estimate for the constant
isotropic reference kernel only.

## 5. Native centered current and receiving fidelity for the exact semigroup

Let g be the original native Student ground. Let F be the SAME bounded
NGB field, and put A_gF=int|D_gF|nu. For any a>0, exactly as in VSC,

    [L_q P_a(gF)(v)-F(v)L_q P_a g(v)]/g(v)
          =(1/2)int H_(a,v)(y)D_gF(v,y)dy,

so

    |L_q P_a(gF)-F L_qP_a g|/g<=C A_gF,                   (SVS14)
    |P_a(gF)-F P_a g|<=C a g A_gF.                        (SVS15)

All reference velocities are retained. The first bound has NO inverse
age factor. The second follows from the positive receiving kernel
bound SVS8, not from a receiver work estimate.

The Student potential bound |L_0g|<=C g gives, for a<=A fixed,

    e^(-Ca)g<=g_a:=P_a g<=e^(Ca)g.                        (SVS16)

Thus binary affinity yields the full absolute receiving estimate

    P_a[g|F-i|](v)
       <=C_A g(v)|F(v)-i|+C a g(v)A_gF(v),  i=0,1.        (SVS17)

After integration on the actual original prereward population, the
right side has the linear native budget C_A d_j. This is a genuine
same-field reference-velocity statement, uniform for 0<a<=A.

## 6. Regularized field, full curvature, and age derivative

Define the exact stable regularization

    F_a=P_a(gF)/g_a,
    0<=F_a<=1.                                            (SVS18)

The VSR signed-row duality proof, using SVS14--16, gives

    A_(g_a)F_a<=C_A A_gF,                                 (SVS19)

uniformly for 0<a<=A. Relative derivatives of g_a are uniformly
bounded by differentiating g in its positive convolution; its complete
frozen-row potential is uniformly bounded by Student comparability.
These are the only ground facts used in that duality proof.

SVS9 and positivity of P_a(gF), P_a(g(1-F)) give

    |D_v^k F_a|<=C_k a^(-k/sigma)min(F_a,1-F_a).           (SVS20)

For each fixed reference age these derivatives therefore have a
LINEAR native original-sender L1 budget, exactly as in VSR11.

Most importantly, this is now an actual semigroup-age derivative:

    partial_a F_a
       =[L_0 P_a(gF)-F_a L_0g_a]/g_a
       =(g/g_a) C_a^1F +(F-F_a)(L_0g_a/g_a).              (SVS21)

SVS14--16 imply the pointwise bound

    |partial_a F_a(v)|<=C_A A_gF(v),     0<a<=A.           (SVS22)

Consequently the full age variation is paid at the ORIGINAL sender:

    int_0^A |partial_a F_a(v)|da<=C_A A_gF(v),
    int E_(M_t) g(V) int_0^A
                   |partial_a F_a(t,X,V)|da dt<=C_A d_j.  (SVS23)

The factors depending on fixed A have been absorbed in C_A. F is
held at the same physical time and spatial coordinate while a varies.
There is no source-age occupation change hidden in SVS21--23.

For MSO's reference coefficient kappa and horizon tau, use a=kappa tau.
Its velocity marginal is EXACTLY P_a, so all the displayed receiving,
centered-current, curvature and pure reference-age estimates apply.

## 7. What remains distinct

The full kinetic reference future also displaces x by
tau v+S_tau^x and advances physical time. SVS23 pays changing the
VELOCITY reference age at fixed (t,x); it does not pay either of those
additional changes. Their exact Duhamel error remains the hybrid
occupation identified in VSC14--15, unless a signed native argument
avoids that occupation.

The parameter a here is the independent stable velocity-smoothing
time. It must not be identified with an actual age since a physical
product birth without also changing the law and differentiating that
law. No such identification is made.

This theorem strengthens the positive part of the reference comparison.
It does not prove the remaining covariance/current criterion or the
original target estimate.

Exact dependencies:

- VSC, native_velocity_smoothing_current_paid_at_original_senders.md,
  0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d: centered identity and native conversion.
- VSR, student_velocity_regularization_preserves_native_curvature.md,
  287c446373a1c18052956a1c3f581ec515f55706: signed-row curvature duality.
- NGB v2, 2c07b3240b5265ba83bfe59e03f373e114d57ef8, and NLA v2,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9: actual native inputs.

All constant-reference kernel facts needed above have been derived in
Sections 1--4. No external regularity theorem is imported.
