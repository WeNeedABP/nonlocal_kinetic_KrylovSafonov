# Complete physical payment for the coevolving velocity bridge

Date: 2026-11-15 UTC. Author: /root. Abbreviation: **CVP**, version 2.
Status: auxiliary reduction; independent audit requested. The terminal
dilation estimate and the target remain unresolved.

## 1. Exact source bindings and experiment

Use KCO version 2, Git blob
`7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e`, and its definitions of
K_a, the probability convolution Q_(a,b), the conservative age generator
A_a, the soft terminal k_*, k_a=Q_(a,b_*)*k_*, and Z_*=K_(b_*)*k_*.
The original physical estimates used below are RKP
`d2e192bdf1acc218c770f314434f07260a7b53a8` and RKR
`bab46f6afa2c623590d1bcb012530cd2bbad71a4`.

Let a=A tau, t=T-tau, W=V+y, F=X+tau W+epsilon Z, and set

    b(v)=g(v)/Z_*(v),
    dN=b(V)K_a(y)k_a(W)dM_t dy dgamma(Z).

Here M is the SAME original first-product population, q is its actual
even elliptic row, epsilon is fixed on the characteristic, and u(F) is
the unrestricted posterior E_N[I|F] for THIS experiment. Define

    R=E_N (I-u)^2,
    L=int b(V)p_a(y)k_a(W)(I-u)^2 dM_t dy dgamma,
    D=E_N [y.grad log k_a(W)](I-u)^2.

The literal source loss is S, with the same likelihood and posterior.
All references to physical receiving squares or large receiving loss
mean the full original q row and the same posterior; no reference
transition is substituted for the original physical dynamics.

## 2. The ground is admissible with uniform relative constants

For j=1,2, positivity and differentiation on the soft terminal give

    |D^j Z_*|=|K_(b_*)*D^j k_*|<=C_j Z_*.

The constants C_j are independent of b_*. The first two logarithmic
derivatives of g and hence of b are uniformly bounded, independently
of b_* and A. Integrating the log-gradient on unit segments gives the
required local translation ratios. KCO17 also gives

    0<b(v)<=C_(b_*) <v>^-sigma.

Thus b is positive and bounded. Its absolute bound may depend on b_*,
but RKP's constants are homogeneous in the ground and depend only on
the relative derivative and local ratio bounds. They can be fixed
BEFORE A and b_* are chosen. This avoids a circular choice of reference
age acceleration.

The terminal has uniform relative derivatives as well, because
|D^j k_a|<=C_j k_a by probability convolution. It need not retain the
original soft-exponential tail. The proof below never assumes that it
does.

## 3. Complete receiving current and retained dissipation

For each physical mark w, hold the original reference displacement y
fixed. The incoming ground is b(V+w)k_a(V+w+y). After changing the
incoming y variable to W-(V+w), the frozen sender coefficient remains
q(t,X,V,w). Consequently the same elementary current split as RKP gives

    J=int k_a(W)(I-u(X+tau W+epsilon Z))^2
           [-L_q^v{b(v)K_a(W-v)}]_(v=V)
           dW dM_t dgamma.

This is RKP7's COMPLETE kernel representation of the physical current.
It already contains the terms of PRC's separate posterior-increment
decomposition; adding those terms to it would count them twice. This
formula describes the same physical process; q is neither shifted nor
differentiated. Inserting the pointwise bound RKP4 with
ground b proves

    J <= C_0 R+(C_1/a)L.

Splitting the original row into the constant lambda_0/2 core and its
elliptic residual, exactly as in RKR, retains the same fractions:

    J <= C_0 R+(C_1/a)L
                    -c_sm D_sm-c_lg R_lg,             (CVP1)
    c_sm=lambda_0/(4 Lambda_0),
    c_lg=lambda_0/(2 Lambda_0).

The constant-core covariance vanishes; the covariance of the full row
does not. These are the full physical negative forms for the new
experiment, not the old experiment's conditional expectations.

No full-tail legality is being inferred from fast terminal decay. In
fact the exact receiving identity is

    b(V+w) int K_a(W-V-w)k_a(W)dW=g(V+w).            (CVP2)

It reduces the complete large receiving mass to the original Student
test. KCO18 supplies the weighted first W moment needed by transport
and cutoff integration. At fixed positive age floors the likelihood
has bounded relative output derivatives, inherited from K_a and k_a;
the small-mark pairing is therefore finite by evenness and second
derivative bounds. These justify the current identity in the same
regularized finite-prefix/native order as RKP and RKR.

## 4. Exact critical reduction

KCO20 and the literal birth derivative give

    R'=J-S-(sigma+1)L/tau-D/tau
             -A E_N[(A_a k_a)/k_a times (I-u)^2].    (CVP3)

KCO21 bounds the last term by c(tau)R, where

    c(tau)=1/[tau exp(CA tau)E_1(CA tau)].

Choose A>=max(1,2C_1/(sigma+1)), then choose b_*>AH. All constants
used in choosing A were already fixed. From (CVP1)--(CVP3),

    R' <= [C_0+c(tau)]R-S
            -(sigma+1)L/(2tau)-D/tau
            -c_sm D_sm-c_lg R_lg.                  (CVP4)

The positive integrating factor

    omega(tau)=E_1(CA tau)exp[-(C_0+C_2)tau]

satisfies omega'/omega=-c(tau)-C_0-C_2 and has the exact leading
behavior log(1/tau)+O(1) at zero, with coefficient one.

Therefore the ONE remaining sufficient signed-prefix estimate is

    int omega(-D/tau)
       <=int omega[(sigma+1)L/(2tau)+c_sm D_sm
                                     +c_lg R_lg+C_2 R]+E_native. (CVP5)

The integrals must use the actual horizon region, actual coarse/fine
faces, full original sources, and the inherited fixed-prefix native
limit. If CVP5 held with a structurally controlled vanishing native
error, the literal positive source and zero original initial face
would force a c/log(1/tau) lower risk and contradict KCO's constant
native fine budget. This implication is conditional: CVP5 is NOT
proved here.

## 5. What changes and what does not

The normalizer is now fixed on the parent. The nonconservative-looking
age bulk is represented by a genuine probability resolvent, and its
coevolving-terminal force is paid at the exact critical clock. These
are concrete changes to the observation and its ledger. The terminal
dilation involving the hidden spatial coordinate remains. A common
transition in W does not supply CVP5 for F=X+tau W.

Next executable action: estimate the signed D term together with the
FULL resolvent receiving structure, or derive a terminal coevolution
for the age-plus-dilation flow and explicitly test both its parent
normalizer and its native fine budget. Neither change may delete the
hidden-X dependence.

## Version and audit repair

Version 1, Git blob `00c12764b233ccd2b55ff1c27bd84c37a7b3dcb6`, is
preserved in `../versions/fixed_ground_physical_payment_v1.md`.
The lag-worker review found that its first Section 3 display appended
PRC's separate negative forms to the already complete RKP7 kernel
integral. Version 2 deletes that double counting. The retained bound
CVP1 is derived only by the displayed constant-core/residual row split,
as in RKR; CVP1--5 themselves are unchanged. The v1 exact display must
not be used. This correction does not prove the remaining CVP5.
