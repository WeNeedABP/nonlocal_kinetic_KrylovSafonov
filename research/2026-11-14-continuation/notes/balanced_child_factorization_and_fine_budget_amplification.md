# Balanced children: exact factorization and the remaining fine-budget gate

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **BCF**, version 1.
Status: exact native postbirth factorization and scoped scalar calibrations.
No native feedback closure or target counterexample is claimed.

## 1. Literal postbirth factorization in the fixed-output ledger

Let M_i(t) be the original color-i population after its literal source
strip has ended at b. Thus, for b<=s<=t,

    M_i(s)P^q_(s,t)=M_i(t).                              (BCF1)

Fix T and the output tag F, including a fixed latent Gaussian tag
where needed. Write H for the complete positive IRA multiplier
h(F)k(W)H_0/z of RBE22. Then n_i(t)=H(t)M_i(t), with the exact
Doob-plus-potential equation RBE23.

At a time s>=b, insert the extended balanced source

    S_i(s,dz,F)=beta(s)r_i^orig(s,F)n_i^orig(s,dz,F),
    r_0^orig=u^orig,   r_1^orig=1-u^orig.                (BCF2)

Continue it by the SAME fixed-output RBE23 linear equation, with
all its potentials and terminal weights retained. Undoing H changes
BCF2 into the original-q source
beta(s)r_i^orig(s,F)M_i(s,dz). The factor r_i^orig(s,F) is constant
in the subsequently continued physical state. Therefore BCF1 gives
the exact accumulated one-generation child population

    n_i^child(t,dz,F)
       =n_i^orig(t,dz,F)
              int_(s_0)^t beta(s)r_i^orig(s,F)ds,       (BCF3)

for s_0>=b. No physical row, source history, or reference potential
has been changed in this identity.

Thus the child preserves the original conditional latent law GIVEN
(color,F) at time t. Its coefficient, however, remembers earlier
posterior values at that same fixed output. Its total mass contains

    sum_i int p_i^orig(t,F)
                   int_(s_0)^t beta(s)r_i^orig(s,F)ds dF, (BCF4)

not the integral of the risk at the source time. This is the precise
cross-time propagation quantity. The source's own instantaneous mass
is 2beta(s)R_orig(s), as proved in BCP, but that fact does not replace
BCF4.

## 2. Self-consistent feedback reduces to an exact two-color ODE

If the same extended balancing rule uses the TOTAL current posterior,
the postbirth ansatz remains

    n_i^tot(t,dz,F)=A_i(t,F)n_i^orig(t,dz,F).

At every displayed F its exact equations are

    A_0'=beta u_tot A_0,
    A_1'=beta(1-u_tot)A_1,
    u_tot=A_1p_1/(A_0p_0+A_1p_1),       A_i(s_0)=1.     (BCF5)

Primes here are physical forward time derivatives; the original
p_i(t,F) keep their actual evolution. The projected births are equal:

    p_0 A_0'=p_1 A_1'=beta a_tot,
    a_tot=(A_0p_0)(A_1p_1)/(A_0p_0+A_1p_1).            (BCF6)

Thus the instantaneous total birth mass is 2beta R_tot, and the
old-posterior birth loss lies between beta R_tot/2 and beta R_tot.
All subsequent conditional latent laws remain the original ones
given (color,F). Their relative output/color weights need not stay
bounded.

For constant original p_0,p_1 at one output, put P_i=A_i p_i,
D=P_0-P_1 and B(t)=int_(s_0)^t beta. Then D is constant and

    (P_0+P_1)^2=D^2+4p_0p_1 exp(B(t)).                 (BCF7)

This is a useful exact calibration of the feedback growth, not
an assumption on the actual native projected densities.

## 3. Bounded multipliers would preserve the native budgets

If one proves or imposes

    1<=A_i(t,F)<=K                                      (BCF8)

with a structural K independent of the fine prefix, then

    R_tot(t)<=K R_orig(t).                              (BCF9)

Indeed the harmonic-mean function p_0p_1/(p_0+p_1) is increasing
in each argument and homogeneous of degree one. Every nonnegative
native error or quadratic work integral is also bounded by K times
its original value, because the latent multipliers are pointwise
bounded. This would retain the constant fine budget and linear
native power.

Equation BCF5 alone gives only
A_i<=exp(int beta). For beta of order 1/(tau z), this permits a
power of z; for beta of order 1/tau it permits a power of 1/tau.
A bounded cap can enforce BCF8, but then the missing source action
after saturation must be paid elsewhere. It is not legitimate to
keep the uncapped cancellation and the capped budget simultaneously.

## 4. Bounded original birth mass and bounded total mass do not suffice

Here is a simple scalar OUTPUT calibration, not a native process.
On z in [1,M], take constant densities

    p_0=1-alpha,   p_1=alpha,   M=1/alpha,
    a=p_0p_1=alpha(1-alpha).

The original integrated fine risk is a(M-1)<=1. For one-generation
balanced births with beta=C/tau, the relation dt=tau dz gives

    P_i(z)=p_i+C(z-1)a.                                (BCF10)

The total inserted mass is 2C a(M-1)<=2C, and the augmented mass
at every time is at most 1+2C. Nevertheless its Bayes risk obeys,
for 0<alpha<=1/2 and 1<=z<=M,

    P_0P_1/(P_0+P_1)>=c_C alpha(z-1).

Integrating in z gives a lower bound of order 1/alpha. Thus even
a bounded TOTAL augmented mass and bounded integrated risk-selected
birth mass do not preserve the constant fine risk budget.

The issue is the propagation after each birth, not merely an
unbounded population normalization. This calculation does not have
the native common future reward or physical source history, so it
only excludes that proposed mass-only inference.

## 5. A logarithmic-clock feedback can also have finite birth mass

A second scalar calibration matches the critical logarithmic scale.
Take, for z>=z_0>1 and p>0,

    p_0^orig(z)=p_1^orig(z)=c z^(-p-1),
    beta=2p/(tau z).

The original fine risk has finite integral. Symmetry in BCF5 gives

    A_0(z)=A_1(z)=(z/z_0)^p,
    R_tot(z)=c/[2 z_0^p z].                             (BCF11)

Its fine risk integral diverges like log M, whereas

    int 2beta R_tot dt
            =(2pc/z_0^p)int_(z_0)^infinity z^(-2)dz
            <infinity.                                (BCF12)

The total augmented mass is 2c/(z_0^p z), hence is bounded and
even tends to zero. Finite total balanced birth mass therefore
does not rule out exactly the critical fine-risk floor that the
native argument must contradict. This is again a scalar
calibration, with no claim of native realizability.

## 6. Exact remaining native action

BCF3--6 supply a positive correlated-child construction whose
reference and physical currents can be written exactly. They also
show why its original birth-mass estimate is insufficient. A useful
closure would need one of the following genuinely additional bounds:

- a structural cap on the actual multipliers while retaining the
  required source cancellation;
- a bound on the cross-time calibration in BCF4 strong enough to
  preserve the constant fine budget and native work;
- another exact signed current which pays the amplification when
  BCF8 fails.

The compensated field estimates RBE/RHP are relevant candidates
for the last two options. They are not invoked here as if they
already bounded a new correlated population's fine risk. The
instantaneous balanced-source cubic gain, its subsequent path
weight, and its final fine budget are distinct obligations.

Exact source bindings: BCP v1 `0e45c9f2b441592c7095ef49ecd4ad0278c4c13b`;
RBE v1 `4b0ab86d1c1b91b6762a6d1ffba6a3ef03f7d9a6`;
RHP v1 `c20cfd466465cf2bb12bb6f939a0df2a41602ab0`.
Root proposed the exact postbirth factorization BCF3; this author
checked it, derived the feedback ODE, and supplied the two scalar
fine-budget calibrations. No target conclusion is claimed.
