# The reference stable order can be independent of the physical order

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **ROD**, version 1.
Status: proved extension of the RKP/KCO/CVP auxiliary reduction.
The terminal-dilation estimate and the target remain unresolved.

This note records a constructive freedom that survives the new
calibrations: the independent observation reference need not have
the same stable order as the original physical generator. In
particular the explicit Cauchy reference can be used for every
physical 0<sigma<2. No physical row or actual parent law is changed.

Exact inputs read in this run: RKP v1,
d2e192bdf1acc218c770f314434f07260a7b53a8; RKR v1,
bab46f6afa2c623590d1bcb012530cd2bbad71a4; KCO v2,
7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e; and CVP v2,
5af623dcc8e27e37fc38c7a88b33c495aadc1dc9.
The proof below supplies the changed scaling interface.

## 1. Two orders and one unchanged original row

Let sigma in (0,2) be the physical order, and let

    L_q^sigma phi(v)
      =PV int [phi(v+w)-phi(v)]q(t,x,v,w)
                                    |w|^(-d-sigma)dw,

where q is the actual increment-even row,
lambda_0<=q<=Lambda_0. Fix independently any reference order
beta in (0,2), and let p_a^beta be its isotropic stable density.
Define

    K_a^beta(y)=int_a^infinity p_b^beta(y)db/b,
    ell=a^(1/beta).

Exactly as in RKP1, this reference has

    K_a^beta(y) asymp (ell+|y|)^(-d),
    |D^j K_a^beta(y)|<=C_j(ell+|y|)^(-d-j), j=1,2,
    int_(ell<=|y|<=r/2)K_a^beta(y)dy
                              >=c log(r/(2ell)).      (ROD1)

On the central region |y|<=K_*ell it also has the lower face bound

    p_a^beta(y)>=c_(K_*)ell^(-d).                    (ROD2)

The reference density does not need the physical tail exponent
for this central bound.

## 2. The full physical supersolution bound still holds

Let b(v) be a positive bounded sender ground with the same bounded
first two relative derivatives and local translation ratios as RKP.
For every fixed W and every original frozen row,

    -L_q^sigma[b(v)K_a^beta(W-v)]
      <=C_0 b(v)K_a^beta(W-v)
                +C_1 a^(-sigma/beta)b(v)p_a^beta(W-v).
                                                            (ROD3)

The constants depend on d,sigma,beta,lambda_0,Lambda_0 and the
relative ground constants, not on a, W, the native model, or any
regularity of q.

Here is the complete changed part of RKP's proof. In the central
region ell<=1, |W-v|<=K_*ell, the paired Hessian calculation on
|w|<=ell costs at most C b(v)ell^(-d-sigma). On |w|>ell the
outgoing term has the same bound and all incoming positivity is
retained. Formula ROD2 pays this by
C ell^(-sigma)b p_a^beta, which is the second term in ROD3.

In the intermediate region ell<<r=|W-v|<=r_0, the paired inner
action and the complete outer outgoing contribution each cost
C b r^(-d-sigma). The retained incoming marks w=(W-v)-z,
ell<=|z|<=r/2, contribute at least

    c lambda_0 b r^(-d-sigma)log(r/(2ell)).

Choosing K_* large therefore makes the full physical generator
nonnegative there. This argument uses the physical order sigma
only in the original mark density; it uses beta only through
the reference scale ell and ROD1.

When r>=r_0 or ell is bounded below, use bounded relative kernel
derivatives on a fixed small mark ball and the finite full large
rate, retaining incoming positivity. This gives the C_0 bK term.
These regions cover all parameters, exactly as in RKP. At fixed a
the bounded ground and bounded reference kernel also make the
full large action finite. No physical receiving mark has been
replaced by a beta-stable mark.

Thus ROD3 follows without equating beta with sigma.

## 3. The coevolving velocity bridge and native interfaces

Use KCO for the REFERENCE order beta. Fix the same soft positive
integrable terminal k_*, and a terminal reference age b_*>0.
Set

    k_a=Q_(a,b_*)^beta*k_*,
    Z_*=K_(b_*)^beta*k_*,
    b(v)=g_sigma(v)/Z_*(v),

where g_sigma is the original physical Student ground. For
0<a<=b_*, KCO gives

    K_a^beta*k_a=Z_*,
    Pi_a(v,dW)=K_a^beta(W-v)k_a(W)dW/Z_*(v).

Use the SAME original population M_t and immutable I, and observe

    F=X+tau W+epsilon Z,
    dN=b(V)K_a^beta(W-V)k_a(W)dM_t dW dgamma(Z).

Its parent marginal is exactly g_sigma(V)M_t. All posteriors below
belong to this experiment. The first two relative derivatives of
k_a and b are bounded uniformly in a and b_*, exactly as in CVP.
The absolute boundedness of b follows from
Z_*(v) asymp <v>^(-d).

KCO's weighted velocity moment proof uses only the critical
|y|^(-d) reference tail, the fixed integral of k_a, and the
original g_sigma. Hence, for 0<p<=min(1,d),

    g_sigma(v)int |W|^p Pi_a(v,dW)<=C                (ROD4)

uniformly in a. The actual displacement moment and unchanged
bad-parent fidelity therefore give the same constant native
fine budget in the established fixed-prefix/native limit order.
A buffered source strip also retains the predictor-uniform
positive source floor whenever a(tau) stays in a fixed positive
compact reference-age interval there.

The full physical receiving identity remains exactly

    b(V+w)int K_a^beta(W-V-w)k_a(W)dW=g_sigma(V+w).

This pays the actual large receiving tails. It does not introduce
a physical beta-stable channel.

## 4. The correct age schedule and retained physical forms

Choose

    a(tau)=A tau^(beta/sigma),             0<tau<=H,
    b_*>A H^(beta/sigma).

Define R as the actual Brier risk, L by replacing K_a^beta with
p_a^beta in its likelihood, D=E_N[(W-V).grad log k_a(W)](I-u)^2,
and S as the literal positive birth loss.

The exact reference identities are

    partial_tau K_(a(tau))^beta
                         =-(beta/sigma)p_a^beta/tau,
    div_y(y K_a^beta)=beta p_a^beta.

Consequently the full characteristic ledger is

    R'=J-S-beta(1+1/sigma)L/tau-D/tau
                   -a'(tau)E_N[(A_a^beta k_a)/k_a (I-u)^2].
                                                            (ROD5)

This keeps the changing hidden kinetic coordinate and every
coevolving-terminal force. Its lower-face coefficient is not
sigma+1 unless beta=sigma.

Apply ROD3 only to the elliptic residual row, and retain the
constant physical core exactly as in RKR. It gives

    J<=C_0 R+C_1 a^(-sigma/beta)L
                          -c_sm D_sm-c_lg R_lg,       (ROD6)
    c_sm=lambda_0/(4 Lambda_0),
    c_lg=lambda_0/(2 Lambda_0).

The negative forms use the actual sigma-stable row and the new
experiment's own posterior. Since

    a^(-sigma/beta)=A^(-sigma/beta)/tau,

one structural A can be fixed so that

    C_1 A^(-sigma/beta)<=beta(1+1/sigma)/2.

The ground constants used to select A precede the subsequent
choice of b_*, as in CVP. This leaves a positive fixed fraction
of the lower-age payment and both actual negative forms.

## 5. The exact logarithmic clock also survives

The soft terminal satisfies L_0^beta k_*>=-C_beta k_*.
KCO's probability convolution and full resolvent argument give

    A_a^beta k_a>=-[r(C_beta a)/a]k_a.

The final term of ROD5 is therefore bounded above by

    c_beta,sigma(tau)R,
    c_beta,sigma(tau)
                 =(beta/sigma)r(C_beta a(tau))/tau.   (ROD7)

Its exact integrating factor can be normalized as

    omega(tau)=(sigma/beta)E_1(C_beta a(tau))
                                      exp[-(C_0+C_2)tau].

Indeed

    omega'/omega=-c_beta,sigma-C_0-C_2,
    omega(tau)=log(1/tau)+O(1),            tau->0.

In particular c_beta,sigma(tau) has the same leading
1/[tau log(1/tau)] behavior with coefficient one.
No arbitrary power clock has been introduced.

The remaining sufficient signed-prefix condition is the same
kind as CVP5, with this omega and the coefficient
beta(1+1/sigma)/2 in front of L/tau. The terminal dilation
-D/tau has not been estimated by this note.

## 6. Useful freedom and exact limitation

Taking beta=1 makes the entire reference kernel and its Cauchy
calibrations explicit for EVERY physical sigma in (0,2). Thus
a genuinely Cauchy-specific positive reference estimate, if
found, need not be confined to equations of physical order one.
This statement is a freedom of the observation only; it does
not reassign the original ellipticity class or drop its tails.

ROD does not prove Cauchy Shannon source monotonicity, a full
marked-potential inequality, or the remaining dilation bound.
Its concrete contribution is the independently checked physical
payment and exact clock when the two stable orders differ.

