# A negative-type metric for frozen many-copy spreads

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: complete auxiliary proof, author checked; fresh review requested.
This supplies a favorable sign for the full-feature quadratic linearization
of the mass-Hilbert primitive. It does not sign its complete nonlinear
physical transport or prove projected occupation.

## SNT1. A conditionally negative definite rational-power kernel

Let A>0, 0<=B<=A, C>0 and 0<p<=1. Then

    K_p(x,y)=(x-y)^2/[A(x^2+y^2)-2Bxy+C]^p

is conditionally negative definite on R: for every finite real signed
measure mu of compact support and total mass zero,

    double integral K_p(x,y) dmu(x)dmu(y)<=0.       (SNT1.1)

The same statement holds for finite complex measures with the second
factor conjugated; interpret the quadratic form as real. Compact support
can be replaced by sufficient absolute integrability of the displayed
kernels. No zero-first-moment constraint is needed.

First take p=1. Set D=A(x^2+y^2)-2Bxy+C. The elementary identity is

    K_1=1/A - [2(A-B)xy+C]/(A D).                  (SNT1.2)

The numerator is a positive definite kernel, being the sum of two rank-one
positive kernels with nonnegative coefficients. The reciprocal denominator
is positive definite: for r>=0,

    exp(-rD)=exp(-rC) exp(-rA x^2) exp(-rA y^2)
                         sum_(n>=0)(2rB)^n x^n y^n/n!

is positive definite, and D^(-1)=integral_0^infinity exp(-rD)dr.
One can either use the Schur product theorem or multiply these explicit
positive feature series to see that [2(A-B)xy+C]/D is positive definite.
Consequently SNT1.2 paired with a zero-mass measure is nonpositive.

For 0<p<1 use the positive Stieltjes representation

    D^(-p)=(sin(pi p)/pi)integral_0^infinity
                                  y^(-p)/(D+y) dy.             (SNT1.3)

At every y>0 the p=1 result applies with C replaced by C+y. Multiply by
(x-y_velocity)^2 and integrate with the positive weight. On a compact
velocity support, absolute integrability against the total variation of
mu tensor conjugate(mu) follows from C>0 and the elementary Stieltjes
identity. Hence Fubini is justified and SNT1.1 follows. The integration
variable in SNT1.3 is unrelated to the second velocity argument.

If C decreases to zero, the assertion survives wherever the continuous or
extended limit is well-defined and the quadratic forms converge. The
application below keeps a positive regularizer and therefore needs no
singular-limit convention for this lemma.

## SNT2. The exact frozen-spread specialization

Fix N>=2, 0<sigma<2, epsilon>0, and N-2 scalar numbers
u_3,...,u_N. Form

    R_N(v,w,u)^2=sum_(i=1)^N |V_i-Vbar|^2,
    V=(v,w,u_3,...,u_N).

Then

    K(v,w)=(v-w)^2[epsilon^2+R_N(v,w,u)^2]^((sigma-2)/2)

is conditionally negative definite in v,w. For N=2 this follows with
A=B=1/2 and C=epsilon^2. For N>2 put

    b0=(N-2)^(-1)sum_(i=3)^N u_i,
    S0=sum_(i=3)^N |u_i-b0|^2,
    x=v-b0, y=w-b0.

A direct expansion gives

    epsilon^2+R_N^2
      =[(N-1)/N](x^2+y^2)-(2/N)xy+epsilon^2+S0.

Apply SNT1 with A=(N-1)/N, B=1/N, C=epsilon^2+S0, and
p=1-sigma/2 in (0,1). Positive averaging in the frozen u variables preserves
the negative-type property. In particular the frozen variables may be iid
samples of any posterior with the integrability needed for the averaging.

## SNT3. A full-feature sign missed by a featurewise moment comparison

For a compactly supported probability velocity measure pi and a finite
compactly supported signed measure mu of mass zero, define Gaussian
features, for t>0 and z in R,

    Q(t,z)=integral exp(-t(v-z)^2) dpi(v),
    q(t,z)=integral exp(-t(v-z)^2) dmu(v),
    j(t,z)=integral v exp(-t(v-z)^2) dmu(v),
    e(t,z)=integral v^2 exp(-t(v-z)^2) dmu(v).

For every even N>=2,

    integral_0^infinity exp(-epsilon^2 t)t^((1-sigma)/2)
          integral_R Q(t,z)^(N-2)[e(t,z)q(t,z)-j(t,z)^2] dz dt
      <=0.                                                     (SNT3.1)

Indeed symmetrize the v,w pairing to obtain

    e q-j^2=(1/2)double integral (v-w)^2
                     exp(-t[(v-z)^2+(w-z)^2])dmu(v)dmu(w).

Expand Q^(N-2) by independent pi samples. The Gaussian-center integral is
sqrt(pi/(Nt)) exp(-t R_N^2). Integrating t leaves the positive constant

    (1/2)sqrt(pi/N) Gamma(1-sigma/2)

times the SNT2 quadratic form. The sign is therefore nonpositive.
For complex mu replace e q-j^2 by Re(e conjugate(q))-|j|^2.
All operations are justified first for compactly supported measures and
positive epsilon by absolute integrability: near t=0 the combined factor
is t^(-sigma/2), integrable because sigma<2; at infinity epsilon gives
exponential decay. SNT1 then supplies the sign.

This is an integrated identity. The expression e q-j^2 at one Gaussian
feature need not be nonpositive for a signed mu; it is not being signed
by a pointwise moment inequality.

## SNT4. Scope for the mass-Hilbert primitive

In MHP use N=2k, k>=1, and let physical time be tau. At an instant when
spatial mass m=m0>0 and conditional mean b=b0 are spatially constant,
linearize the posterior around a homogeneous law pi:

    pi_a=pi+delta u(a)mu,
    integral dmu=integral v dmu=0.

The second constraint makes the spatial mean constant at that instant.
Take smooth real periodic u of mean zero; choose delta small enough for
positivity (or interpret this as the quadratic differential at pi in an
admissible direction). Galilean shifting allows b0=0. For each feature,
physical transport gives Q_tau=-m0 J_a and J_tau=-m0 E_a. Differentiating
MHP's pairing

    <Q^(k-1)J,H Q^k>

and retaining its delta^2 term gives exactly

    m0 k Q^(2k-2) [e q-j^2] <u,|D_a|u> delta^2.    (SNT4.1)

The terms containing the homogeneous J cancel between the two differentiated
factors. H has Fourier multiplier -i sign(xi), so H partial_a=|D_a|,
and <u,|D_a|u>>=0. Integrating the feature weight in MHP and applying SNT3
shows that this full quadratic physical transport is nonpositive.
The same assertion applies mode by mode to general finite Fourier
perturbations, with the complex version of SNT3.

This is only a quadratic linearization. It does not discard the nonlinear
same-label product circulation in CSG3/MHP3. For variable m,b there are
additional terms even at the two-copy level. No monotonicity theorem for
the complete MHP functional is claimed here.

## SNT5. Exact nonlinear feature identity at constant m,b

At an instant with spatially constant m=m0 and b=b0, write B=Q^k and
integrate over the Gaussian center z. For clarity shift b0=0. The Gaussian
identity J=zQ+Q_z/(2t) gives

    B_tau=-m0 z B_a-m0 B_az/(2t)
                      +m0(k-1) B_a B_z/(2kt B).

For Q>0, the feature MHP pairing is
(2kt)^(-1)<B_z,H B>. Its exact physical derivative, integrated in z, is

    m0/(2kt) integral_z <B,|D_a|B>
      -m0/(2kt^2) integral_z <B_z,|D_a|B_z>
      -m0(k-1)/(2k^2t^2) integral_z
                         <B_a B_z/B,H B_z>.                  (SNT5.1)

Derivation: differentiating the skew pairing and integrating in z yields
-(kt)^(-1)<B_tau,H B_z>. For the z-advection term use
integral_z <zB_a,H B_z>=(1/2)integral_z <B,|D_a|B>.
For B_az use <B_az,H B_z>=-<B_z,|D_a|B_z>.
The last term is retained exactly. Gaussian Q is strictly positive for
nonzero positive posterior laws; cutoff/decay assumptions justify the
integrations. This identity is a concrete form of the nonlinear remainder
whose sign or absorption is still missing.

## Diagnostics and remaining task

The scripts probe_mass_hilbert_nonlinear_20261025c.py and
probe_mass_hilbert_extreme_20261025c.py evaluate the exact finite-velocity
kernel obtained after Gaussian-center and feature-scale integration, using
periodic Fourier differentiation. Their outputs are saved separately. They
found no positive constant-m,constant-b transport in their stated finite
samples. These floating-point probes are neither an exhaustive search nor
a proof of nonlinear monotonicity. The exact useful result is SNT1--4.

Next: determine whether the complete SNT5.1 integrated over features is
nonpositive for arbitrary positive posterior fields with constant m,b;
then retain and analyze the actual variable-mass and variable-mean terms.
