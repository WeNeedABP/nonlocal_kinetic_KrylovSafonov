# Audit of covariance-normalized velocity regression

Date: 2026-11-17 UTC. Reviewer: /root/challenge_geometry.
Candidate: ../notes/root_covariance_normalized_velocity_regression_and_exact_pressure_gate.md
Version: NVR26 v1.
Frozen candidate blob: **9076534d2c74641282dcd294fae3d4d1a6f0c625**.
Verdict: **NO_GAP_FOUND in the complete stated positive-parameter scope**.

The complete frozen candidate was read through the repository blob reader.
The reviewer independently reconstructed the directional ground sector,
the matrix penalty and transport tensors, all constants in the collision
bound, and the moment/face/limit qualifications.

Role disclosure: the reviewer authored BCV's full-tail moment lemma and
scalar fixed-ridge specialization, and had reconstructed the candidate's
initial scalar normalized-penalty formulas before freezing. The reviewer
also suggested retaining the arbitrary-rho paid-work version. This is
therefore not a claim of independent discovery or an independent re-audit
of those inherited scalar ingredients. The general directional sector
and matrix extension were checked separately from the written proof.

## 1. Exact hypotheses and moment range

The law is the ordinary conservative natural law with its actual
eta-product birth and actual constant-rate eta reset. The row is the
complete Q=q g(v+w)/g(v), with increment-even bounded original q.
The natural drift and all receiving tails remain.

The candidate requires d+2sigma>3 for its complete transport statement.
This permits one p_0 with 3<p_0<d+2sigma in BCV23--24. Thus all cubic
transport fluxes are integrable, including d=1,sigma>1 and the other
dimension ranges listed. The physical collision argument itself requires
only the indicated finite-second-moment range d+2sigma>2.

The observation is noisy RAW position, with no copied or observed
velocity. The field U is the actual bounded future harmonic field.
The rho,zeta,epsilon parameters are strictly positive and fixed during
physical differentiation. These restrictions are used throughout.

## 2. Directional sector and full tails

Original increment evenness gives, with g_plus=g(v+w), g_minus=g(v-w),

    b dot L_Q V
       =(1/(2g(v))) int q(b dot w)(g_plus-g_minus)nu(dw),

    b^T Gamma_Q(V)b
       =(1/(2g(v))) int q(b dot w)^2(g_plus+g_minus)nu(dw).

Small-mark pairing makes the first integrand O(|w|^2); at large marks
its receiving first moment is finite in the stated regime. The second
formula is finite in the second-moment regime. No formal principal-value
cancellation of an infinite large first moment is being used.

Cauchy--Schwarz gives exactly

    |b dot L_Q V|^2 <=(J_g(v)/2) b^T Gamma_Q(V)b,

because its two integrals are 2g(v) times the directional square and
g(v) times J_g. This verifies the factor 1/2 in NVR4.

For large v and |w|<=|v|/2, g_plus and g_minus are comparable to g(v)
and their difference divided by g(v) is O(|w|/<v>). Thus the triangular
ground quotient is O(|w|^2/<v>^2); its stable integral is O(<v>^-sigma).
Outside this radius, (a-b)^2/(a+b)<=a+b reduces the estimate to the
COMPLETE natural outgoing activity outside a radius at least one.
The Student convolution gives a uniform bound. Bounded v is treated
by the unit split and the same full tail. Hence J_g is uniformly bounded.

This proves a directional matrix sector, not merely a bound by the
trace of Gamma_Q(V). It is sufficient for arbitrary vector coefficients
b(Y) in the subsequent Young inequality.

The upper first/second velocity-generator bounds in NVR5 follow from
the BCV receiving split with powers one and two. The lower bound is
exactly the real reset:

    Gamma_reset(V)=a_*[Sigma_eta+v tensor v].

It uses symmetry, finite covariance and positive covariance of eta.
It is not an assertion about the conditional covariance given X or Y.

## 3. Optimizer, covariance derivative and scalar coercivity

Write Sigma for the current conditional covariance and
c=Cov(U,V|Y). The normal equations for the stated objective are

    a=u-b dot vbar,       (A Sigma+zeta Id)b=c.

The value is r-int m c^T(A Sigma+zeta Id)^(-1)c. Since the conditional
block covariance of (U,V) is positive, c lies in the range of Sigma
and can be written Sigma^(1/2)z with |z|^2<=Var(U|Y). Spectral calculus
then bounds the subtraction by r/A, even if Sigma is singular. This
proves exactly rho r/A<=P<=r, uniformly in zeta and epsilon.

The tilted residual satisfies

    E_y tilde_e^2
       =Var_y U-2A b dot c+A^2 b^T Sigma b
       =Var_y U-A^2 b^T Sigma b-2A zeta|b|^2.

This checks NVR10. In particular the residual needed in the drift
estimate has a controlled square although it is generally not bounded
pointwise and is not the ordinary unpenalized regression residual.

At fixed raw-X output, velocity collision does not change m. The
harmonic product rule gives dc=Cov(U,L_Q V)+E Gamma_Q(U,V).
Differentiating the centered velocity covariance gives precisely the
two drift covariance terms plus Gamma_Q(V). Differentiating the
optimized subtraction is therefore

    d(c^T D^(-1)c)=2b dot dc-A b^T(dSigma)b.

This reconstructs NVR12, including the factor A in front of the
velocity square and tilde_e in its drift. Treating Sigma as a fixed
penalty matrix would give the wrong formula.

## 4. Collision constants and actual reset

Pointwise in sender and output, the sector gives

    2|tilde_e b dot L_Q V|
       <=(A/4)b^T Gamma_Q(V)b+(4C_L/A)tilde_e^2.

Mark Cauchy--Schwarz gives

    2b dot Gamma_Q(U,V)
       <=(A/2)b^T Gamma_Q(V)b+(2/A)Gamma_Q U.

After subtracting A times the velocity square, exactly A/4 remains
negative. The drift error is at most (4C_L/A)r, which is at most
(4C_L/rho)P by scalar coercivity. This gives NVR13 with the SIGNED
coefficient 2/A-1 on W_U. For A>=4 this coefficient is at most -1/2.
For every rho>0 it is at most one, so the displayed positive work
alternative is legal under the actual native budget.

For the real reset L_R V=-a_*V and the tilted normal equation is

    E_y[tilde_e(V-vbar)]=zeta b.

Its drift term is therefore -2a_*zeta|b|^2. The remaining three
square terms are exactly

    -Gamma_R(U-b dot V)-rho b^T Gamma_R(V)b.

This proves NVR15, including its nonpositive sign. The reset is included
only once in the full collision bound. The proof does not declare U
harmonic for the separately subtracted residual row.

## 5. Independent matrix transport reconstruction

Let D_t=partial_t+vbar dot grad_y be the conditional material derivative,
and put T_(j,i)=E_y[(U-u)deltaV_j deltaV_i]. The conservative moment
identities for transport alone give

    D_t c_i
       =-m^(-1)sum_j partial_j(m T_(j,i))
        -sum_j Sigma_(j,i)partial_j u
        -sum_j c_j partial_j vbar_i,

    D_t Sigma_(i,k)
       =-m^(-1)sum_j partial_j(m M_(j,i,k))
        -sum_j[ Sigma_(j,k)partial_j vbar_i
                         +Sigma_(j,i)partial_j vbar_k].

The second is exactly NVR16 after restoring the transported base mass.

Apply these identities to H=int m c^T D^(-1)c. After integration by
parts, the third-tensor term is

    2 int m sum_(j,i)
       [T_(j,i)-A sum_k M_(j,i,k)b_k] partial_j b_i,

which is exactly the candidate's Htilde tensor. The velocity-mean
gradient terms combine to

    -2 int m sum_(j,i) b_i[c_j-A(Sigma b)_j]partial_j vbar_i
       =-2zeta int m sum_(j,i)b_i b_j partial_j vbar_i.

The remaining u-gradient term in dH/dt is -2 int m(Sigma b) dot grad u.
Adding the reverse raw-risk transport 2 int m c dot grad u leaves
2 int m[(rho Sigma+zeta Id)b] dot grad u. These are exactly all three
terms of NVR17, with its stated signs and index contractions.

Thus the covariance penalty flux has not been dropped. In one dimension
the expression reduces to NVR18. Formally at zeta=0 its first coefficient
is rho c/(1+rho), so a uniformly coercive covariance penalty retains a
definite fraction of raw-position transport. The candidate correctly
does not identify this algebraic observation with a proved current limit.

## 6. Positive-parameter legality

For positive zeta, the Schur bound and
max_(lambda>=0) lambda/(A lambda+zeta)^2=1/(4A zeta)
give a uniform bound on |b|. The Student relative score controls
conditional centered moments. In particular, for each output derivative,

    |h dot partial_j c|<=C epsilon^(-1)sqrt(h^T Sigma h),

and partial_j Sigma lies between plus/minus C epsilon^(-1)Sigma
as quadratic forms.

Using D>=A Sigma and D>=zeta Id in
partial_j b=D^(-1)[partial_j c-A(partial_j Sigma)b]
gives the claimed C_(rho)epsilon^(-1)zeta^(-1/2) bound. No derivative
of the original row appears. The conditional mean derivative is controlled
by epsilon^(-1)sqrt(tr Sigma).

The affine intercept may grow with the conditional mean velocity; it
has not been asserted bounded. At fixed parameters, the centered
third-moment transport products and boundary fluxes are dominated after
conditional Jensen by an actual integral of C(1+|V|^3). BCV24 supplies
a moment above three. The collision terms need only the second moment
and actual harmonic work, using NVR5 and mark Cauchy--Schwarz. These
estimates justify localization and the fixed-positive-ridge envelope.

The statement does not supply any bound uniform in zeta on the complete
transport current. That absence is material and correctly stated.

## 7. Native faces and remaining gate

At a true eta-product birth the immutable bit has zero conditional
velocity covariance even after noisy raw-X observation. Thus its
normalized-ridge value is exactly r_X(I). For fixed base law the
minimized objective is a positive contraction quadratic form in the
target field. Its square-root Lipschitz estimate follows either by
the augmented Hilbert-space least-squares construction or by the
positive contraction operator in the explicit formula. It does not
require the affine predictor to be bounded.

The actual U-to-I fidelity therefore transfers the stated values
uniformly in positive zeta. The fine upper comparison P<=r_X is
unchanged. This preserves an established same-observation coarse face;
it does not manufacture a coarse face at every shrinking noise scale.

The current Sigma, old-parent law, and all true reset coefficients remain
those of the same ordinary population. A recent population with a
different source is not covered by a self-source substitution. Moving
epsilon, rho or zeta requires additional derivative terms, none of
which is omitted from a claimed fixed-parameter theorem here.

No correction is requested. The audited result is the directional sector,
uniformly comparable normalized regression potential, full collision
bound and exact pressure transport identity in the stated moment regime.
The transport inequality, parameter-limit schedule and unrestricted
native communication conclusion remain open.
