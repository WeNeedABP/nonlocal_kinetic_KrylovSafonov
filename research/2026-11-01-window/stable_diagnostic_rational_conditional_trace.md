# Rational observation pays the conditional velocity trace premise

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: direct same-pair conditional trace and current inequality.
The mixed velocity-regularity norm of the spatial log-ratio remains unpaid.

## RCT1. Conditional one-dimensional density bound, with all other coordinates

Let a finite phase measure be observed by an independent d-dimensional
rational velocity noise

    p_R(u)=c_d R^3(R^2+|u|^2)^(-(d+3)/2).

Any further common independent observation may be absorbed into the latent
phase measure before adding this final noise. Fix any velocity unit direction
e, write v=z e+v_perp, and condition on all remaining observed coordinates
q=(x,v_perp), as well as on any previously retained label independent of the
fresh observation noise.

Given the latent phase point and the perpendicular rational-noise coordinate,
the scalar rational coordinate has density

    c_d A^(d+2)(A^2+z^2)^(-(d+3)/2),
    A=sqrt(R^2+|u_perp|^2)>=R,

up to its latent translation. Its maximum is c_d/A<=c_d/R. Disintegration
of the latent variables expresses the actual observed scalar conditional law
as a probability mixture of these densities. Therefore

    ||dm_q/dz||_infinity <= C_d/R                      (RCT1)

for almost every q under the old marginal. In particular its scalar ball
mass is at most min(1,2C_d rho/R). This argument remains valid when the latent
measure has no density or velocity moments, and when an earlier Gaussian
observation has correlated x,v coordinates. It uses the independence of the
final rational noise, not a conditional Frostman assertion for the physical
velocity before observation.

## RCT2. A scaled critical norm, allowing constants

For a scalar function f define

    A_R(f)=inf_(f=c+g) [c^2+||g(R .)||_(H^(1/2)(R))^2],

where c is constant and g is in H^(1/2)(R); set A_R(f)=infinity if no such
decomposition exists. The norm of g(R .) is equivalent, with fixed Fourier
conventions, to R^(-1)||g||_2^2+[g]_(dot H^(1/2))^2. Including c avoids
excluding spatial scores that have a nonzero constant velocity limit.

After scaling z=R y, RCT1 is a uniform bounded-density probability premise
for CVT. The proof in `lower_activity_critical_velocity_entropy_trace.md`
then gives constants c_d,C_d>0 such that

    integral exp(c_d |f|^2/A_R(f)) dm_q <= C_d          (RCT2)

whenever 0<A_R(f)<infinity. To include the constant part, use
|c+g|^2<=2c^2+2|g|^2 and reduce the exponential constant. Approximation or
Fatou gives the trace version; smooth tests may simply be retained.
This does not assert a trace estimate from an arbitrary uniformly local
H^(1/2) norm, which would require additional control at infinity.

## RCT3. The local conditional entropy is paid by the local REG entropy

For a positive observed old/recent pair m,n with r=n/m, disintegrate along
the chosen scalar coordinate and write

    M(q)=integral m(q,z)dz, N(q)=integral n(q,z)dz,
    F(q)=integral m(q,z)[(1+r)log(1+r)-r]dz.

For N(q)>0, let D_q be the normalized relative entropy of n(q,.)/N(q)
with respect to m(q,.)/M(q). Entropy variation applied to RCT2 gives

    integral n(q,z)|f(q,z)|^2 dz
        <=C_d N(q)(1+D_q) A_R(f(q,.)).

The exact identities and REG comparison yield

    N(q)(1+D_q)
       <=F(q)+2N(q)-N(q)log(N(q)/M(q))
       <=F(q)+2N(q)+M(q)/e.

Consequently

    integral n(q,z)|f(q,z)|^2 dz
       <=C_d [F(q)+2N(q)+M(q)/e] A_R(f(q,.)).          (RCT3)

The N=0 case is zero. The M=0 case also has N=0 under the actual ratio cap.
Thus no small-mass logarithm or conditional-entropy normalization debt has
been omitted. The tests may depend arbitrarily and measurably on q, provided
the displayed norm is finite or the extended inequality is understood.

## RCT4. The exact remaining current term

For each spatial coordinate i, use the matching velocity direction e_i,
condition on q_i=(x,v_perp_i), and set

    f_i=partial_(x_i) log(1+r),
    T_R(m,n)=sum_i integral [F_i(q_i)+2N_i(q_i)+M_i(q_i)/e]
                                      A_R(f_i(q_i,.)) dq_i.

Here each slice entropy F_i is computed from the SAME observed pair; no
conditional physical-law regularity is inferred. RCT3 gives

    integral n |grad_x log(1+r)|^2 <= C_d T_R(m,n).    (RCT4)

Combine this with the rational posterior-lift flux bound RFE3, where
B=KM/N and M,N now denote full masses:

    |P_R| <= C_d R sqrt(N) B^(1/3) sqrt(T_R(m,n)).     (RCT5)

This is an exact signed-current absolute bound. At positive observation
width the current is defined as in RCC/PWT; if T_R is infinite, the estimate
has no force. For example, a uniform bound A_R(f_i(q_i,.))<=Lambda would
imply

    T_R(m,n)<=d Lambda [F+2N+M/e],

and RFE's Young inequality would hold with the Gaussian inverse-spatial
coefficient A replaced by C_d Lambda. No such Lambda bound is established
here for the actual source populations.

## RCT5. Scope and next obligation

The observation kernel itself pays the conditional velocity concentration
premise, even after freezing spatial position and all other velocity
coordinates. It also pays the local conditional entropy by the actual REG
entropy. This permits the spatially dependent insertion that CVT explicitly
left open for an UNOBSERVED physical velocity law.

What remains is a bound on the mixed critical velocity norm of
partial_x log(1+r), integrated against the local entropy/mass weights in
T_R. Rational smoothing controls pure velocity derivatives of r, but does
not control this spatial derivative or its H^(1/2) velocity norm. No current
closure follows by calling that mixed norm a constant. An actual kinetic
estimate for T_R, or a signed temporal cancellation avoiding it, is still
required.
