# Finite velocity regression: a paid full collision term and the exact transport remainder

Date: 2026-11-17 UTC. Author: /root.
Identifier: **RGR26**, version 1.
Status: complete auxiliary calculation; independent audit requested.
The exact target and the remaining transport/face obligation are OPEN.

This uses the ordinary actual natural law, its true reset subchannel,
the same live harmonic field, and a raw noisy position observation.
It does not replace an ordinary parent by a recent population. The full
collision contribution has a uniform linear clock and actual-work
remainder. The transport term is displayed exactly and is not bounded
by that clock. Observation width is fixed while currents are computed.

## 1. Actual law, field, and bounded velocity features

Let mu_t be the SAME conservative ordinary natural law used in NLA,
with increment row

    Q(t,x,v,w)=q(t,x,v,w) g(v+w)/g(v),
    lambda<=q<=Lambda,       q(v,w)=q(v,-w),
    g(v)=c<v>^(-d-sigma),    eta(v)=Z^(-1)g(v)^2.

Keep its full principal-value convention, canonical ground drift and
all large receivers. The generator contains the genuine constant-rate
reset a_*(Pi-Id), with destination density eta. Let U in [0,1] be the
SAME classical backward harmonic field before its future reward strip:

    (partial_t+v dot grad_x+L_Q)U=0.

Write

    W_U(t)=E_mu int Q(t,X,V,w)|Delta_w U(t,X,V)|^2 nu(dw).

NLA pays the integral of this ordinary work by the native fidelity
parameter. No receiving-source work is inferred.

Choose a FIXED finite vector beta=(beta_1,...,beta_k) in C_b^2(R^d).
Put B=sup_v|beta(v)| and assume

    Sigma_eta=Cov_eta(beta) >= s_0 Id,       s_0>0.       (RGR1)

For example a finite collection of linearly independent bounded smooth
trigonometric features modulo constants has this property under the
strictly positive eta. Constants may depend on this fixed feature
family, but not on the actual rough row, spatial observation width or
the native classical index. No feature dimension or derivative norm is
allowed to grow silently.

The complete natural estimates give

    |L_Q beta(t,x,v)|<=L_0,       Gamma_Q(beta)(t,x,v)<=C_beta Id,
    Gamma_Q(beta)(t,x,v)>=a_* Sigma_eta>=c_0 Id,
    c_0=a_* s_0>0.                                      (RGR2)

Here Gamma_Q(beta) is its matrix jump square. The upper bounds use
paired original small marks, the ground correction
(g(v+w)/g(v)-1)Delta beta=O(|w|^2), and the full uniform natural large
activity bound. They do not use symmetry between sender and receiver.
The lower bound follows from the true reset exactly:

    int eta(v') [beta(v')-beta(v)] [beta(v')-beta(v)]^T dv'
      =Sigma_eta+[E_eta beta-beta(v)][E_eta beta-beta(v)]^T.

Thus this is a pointwise feature-energy lower bound, not an unproved
conditional velocity covariance lower bound.

## 2. Raw position observation and penalized affine regression

Observe Y=X+epsilon Z_x, where Z_x has a fixed strictly positive Student
density k(z)=c(1+|z|^2)^(-p), p>d/2, independently of the actual law.
Keep epsilon>0 fixed. Denote output density by m(y), conditional
expectation given Y=y by E_y, and set

    u=E_y U,           A=E_y beta,
    Sigma=Cov_y(beta),  C=Cov_y(U,beta),
    r_X(U)=int m Var_y(U).

For one fixed theta>0, minimize over scalar a(y) and vector b(y):

    R_theta(U)
       = inf_(a,b) E[(U-a(Y)-b(Y) dot beta(V))^2
                         +theta |b(Y)|^2].              (RGR3)

The penalty is integrated against the ACTUAL output density m, not
Lebesgue measure. There is no artificial output prior. The optimizer is

    b=(Sigma+theta Id)^(-1) C,
    a=u-b dot A,      F=a+b dot beta,
    e=U-F.                                                (RGR4)

It satisfies the exact conditional normal equations

    E_y e=0,       E_y[e beta]=theta b.                    (RGR5)

No conditional Gram lower bound is needed: theta makes the slope
matrix invertible, and the intercept is recovered from the first
normal equation. Both optimizer functions are bounded by a constant
depending only on theta and B, since U lies in [0,1]. For instance
|b|<=sqrt(Var_y U)/(2 sqrt(theta)) follows by writing C=Sigma^(1/2)z
with |z|^2<=Var_y U and maximizing sqrt(s)/(s+theta).

The optimized value and coercivity are

    R_theta(U)=r_X(U)-int m C^T(Sigma+theta Id)^(-1)C,

    [theta/(B^2+theta)] r_X(U)
        <=R_theta(U)<=r_X(U).                             (RGR6)

Indeed 0<=Sigma<=B^2 Id and the covariance Schur inequality give the
lower bound, including singular Sigma. This is a genuine nonnegative
potential comparable to the raw-position risk at fixed theta.

At every fixed epsilon, the kernel's relative spatial score is bounded
by p/epsilon. Differentiating the normalized moments and (RGR4) therefore
gives bounded spatial derivatives of a and b, with constants allowed
to depend on theta and epsilon. Only the observation kernel is
differentiated, not the rough physical row or U in its latent variables.
The actual first velocity moment makes the transport integrals below
finite. At a fixed classical stage the moment equations and localization
give local absolute continuity in time; normal equations remove the
optimizer's time derivative in the envelope calculation.

## 3. Exact reverse physical-time ledger

Freeze the optimizer when differentiating the optimized value, and
assign the live U drift -L_Q U to the physical velocity contribution.
Its remaining drift -v dot grad_x U belongs to transport, as prescribed
by the SAME backward harmonic equation. Direct product differentiation
gives

    -d R_theta(U)/dt = T_theta + C_theta,                  (RGR7)

    T_theta
       =2 E[e V dot grad_y F(Y,V)]
          -2 theta E[b(Y) dot (V dot grad_y)b(Y)],

    C_theta
       =2 E[e b(Y) dot L_Q beta(V)]
          -E Gamma_Q(U-b(Y) dot beta(V)).                 (RGR8)

The square in the second line treats b(Y) as fixed under a physical
velocity jump: physical jumps keep X, the independent position noise,
and therefore Y unchanged. This square includes all cross terms and
every actual jump. There is no extra fresh trace.

To check the sign, the forward physical derivative of e^2 is
L_Q(e^2)-2e L_Q U = -2e L_Q F+Gamma_Q(e).
The penalty has no physical velocity derivative. The forward transport
derivative of the penalty is +theta E[V dot grad_y |b|^2], which explains
its NEGATIVE sign in the reverse T_theta. Finally the explicit optimizer
time derivatives cancel because E[e|Y]=0 and E[e beta|Y]=theta b.
Ignoring the penalty derivative would give an incorrect transport term.

## 4. Full collision is paid uniformly in the spatial noise scale

The elementary square inequality yields pointwise

    Gamma_Q(U-b dot beta)
        >=(1/2) b^T Gamma_Q(beta)b-Gamma_Q(U)
        >=(c_0/2)|b|^2-Gamma_Q(U).

Young's inequality, with the exact same b and e, gives

    2|e| |b| L_0
       <=(c_0/4)|b|^2+(4L_0^2/c_0)e^2.

Combining with (RGR8) proves

    BOX:
    C_theta <= (4L_0^2/c_0) R_theta(U)+W_U
                         -(c_0/4) int m |b|^2.           (RGR9)

The linear clock and the retained negative slope term are independent
of epsilon and theta. The feature family and true reset lower bound
remain structural parameters. The replacement of E e^2 by R_theta is
legitimate because the penalty is nonnegative.

This closes the COMPLETE natural collision contribution, including the
true reset exactly once. It is not an estimate of a residual generator
with an unchanged drift after subtraction. It also does not close the
transport current in (RGR8). Integrating W_U uses ordinary native work,
not instantaneous work under the literal receiving source.

## 5. The exact centered transport remainder

For clarity, define the conditional quantities

    vbar=E_y V,
    d=Cov_y(U,V)                         in R^d,
    S=Cov_y(V,beta)                      in R^(d x k),
    H=E_y[e (V-vbar) tensor (beta-A)]     in R^(d x k).

All exist under the first velocity moment because U, beta, a and b
are bounded at fixed theta. Expanding F=u+b dot (beta-A) in RGR8 and
using (RGR5) gives

    BOX:
    T_theta
       =2 int m sum_j (d_j-sum_l S_(j,l)b_l)
                         (partial_j u-sum_l b_l partial_j A_l)
          +2 int m sum_(j,l) H_(j,l) partial_j b_l.        (RGR10)

The theta b tensor vbar term in E_y[e V tensor(beta-A)] cancels EXACTLY
against the transport derivative of the ridge penalty. Equation RGR10
does not replace a conditional old velocity by a fresh eta mean.

The first term is a residual velocity/label covariance; the second is
a conditional mixed pressure paired with a derivative of the current
optimizer. RGR9 controls neither derivative in RGR10 with the required
tight native clock. Bounding both by generic Student scores introduces
powers of epsilon^-1. No uniform-in-epsilon transport conclusion is
claimed.

Formally, for beta(V)=V with the extra moments and generator estimates
required for this UNBOUNDED feature, S=Sigma and d=C. The first residual
is then theta b. At theta=0 only the mixed-pressure term remains.
This formal cancellation is useful for locating the next obligation,
but the bounded-feature proof above does not authorize removing theta,
using an inverse conditional pressure, or using unbounded beta. Those
steps need their own exact moment and coercivity arguments.

## 6. Native faces, label transfer, and limitations

For two [0,1]-valued fields U and G under the SAME actual prior,

    |R_theta(U)-R_theta(G)|
              <=C_(theta,B) E|U-G|.                     (RGR11)

To prove this, insert each bounded optimizer into the other variational
problem. The penalty is unchanged and the two squared losses differ
by (U-G)(U+G-2F), whose second factor is uniformly bounded. This is
literal same-prior transfer; it does not change the physical row or
the incoming predictor.

At a genuine product birth with the immutable bit I, V is independent
of (I,X,Y), so C=0, b=0, and

    R_theta(I)=r_X(I).                                   (RGR12)

The same equality holds for the literal self-reset source evaluated at
its OWN optimizer. An actual source current would still have to use
the CURRENT optimizer, so RGR12 is not a source substitution rule.

For the native U with E|U-I| small, RGR11 pays the corresponding value
transfer. The upper bound R_theta(U)<=r_X(U) retains the existing
spatial fine-risk budget. A positive coarse face is retained whenever
it is actually established for this raw-position observation; no new
positive lower bound uniform in a shrinking epsilon is inferred.

The remaining target-facing task is precisely to control (RGR10),
including the current optimizer and any moving observation scales,
while retaining those SAME native faces. The coefficient in RGR9 is
already a bounded clock. Neither changing the observation, nor using
a different field at a source, nor replacing a conditional pressure
by its fresh product value is allowed.

## 7. Provenance

- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, supplies the actual
  natural law, true reset, unchanged future harmonic field, fidelity,
  ordinary work and full-tail conventions.
- LCS26, 16ced0ed377166d7c6a8707fc8c2854ab0641e17, keeps the complete
  live physical square and shows why a frozen-label current alone
  is not the live field's derivative.
- VSA26, 00dcd96b05902b1d29efdff39286fe677b237974, absorbs transport by
  true self-reset for a DIFFERENT observation. RGR pays full collision
  for raw X plus finite actual velocity regression; the two estimates
  cannot be added as if they described one potential.
- JCF/JMK use copied finite features and a focal spatial observation.
  RGR instead uses ordinary affine regression, a current ridge penalty
  integrated against the actual output, and full physical reset
  coercivity. It does not inherit the joint-copy transport cancellation.

The root proposed this regression after challenge_geometry derived a
related bounded conditional covariance-square functional. That worker
pointed out the unbounded affine-velocity pressure cancellation; only
its explicitly formal version is recorded here. The current note's
normal equations, full collision bound and exact bounded-feature
transport were independently derived by the root. Independent written
audit is required before checked status.

