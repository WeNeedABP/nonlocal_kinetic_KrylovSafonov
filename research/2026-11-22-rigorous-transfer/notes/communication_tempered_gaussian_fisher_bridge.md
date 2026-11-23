# A finite Gaussian Fisher bridge for tempered color increments

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **TGF35**.
Status: **proved auxiliary finite-mark/full-stable current estimate;
independent audit requested**. Native plateau and fine-face obligations
are not removed.

This extends the exact finite-shift identity behind DFG/IBC to color
increments exp(theta z), 0<theta<=1. The key observed density is
M_i=R^(1-theta)P_i^theta. It retains Gaussian log-semiconvexity and has
an exact change-of-variables relation to the tempered discrete reserve.
The mechanism was requested by `/root/contact_envelope` while deriving
the finite rational-height dual in this run.

## 1. Same priors and exact definitions

Use IBC35, `communication_independent_base_three_slot_gaussian_clock.md`,
exact **31418d02df319ece6ac9cfbb29cd2e6f5697a258**, audited at
**7f277de28fcf5e9bfcdd634a94c2cdc1057502e6**. Its exact antecedents are
GFC28 **2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd** and DFG28
**6c45f5ef67f64b5b5614a29d4c998a536cff4dde**, both read completely.

Let P_*,P_0,P_1 be Gaussian convolutions of finite positive priors with
the SAME actual covariance Gamma. They need not satisfy a sum identity.
Fix

    0<p<=1/4,       a=1-2p,
    R=P_*^a P_0^p P_1^p,       E=int R,
    alpha_* =a,       alpha_0=alpha_1=p.

For a displacement h let b=h^T Gamma^(-1)h and

    m=R(y+h)/R(y),
    z_j=log m-log[P_j(y+h)/P_j(y)],
    z_j^- defined with -h,
    C_j=int R(z_j+z_j^-),
    K_h=int R(m-1)log m<=bE.

The three logarithmic increments have weighted sum zero. For
0<theta<=1 put

    D_i^theta=(1/theta)int R[psi(theta z_i)+psi(theta z_i^-)],
    psi(s)=exp(s)-1-s,
    D^theta=a D_*^1+p D_0^theta+p D_1^theta.          (T1)

These are the actual observation-integrated finite-shift reserves.
No prior, row, covariance or source point is changed.

## 2. The exact geometric-density identity

For i=0,1 define the positive observed function

    M_i=R^(1-theta)P_i^theta.

It is not claimed to be the Gaussian convolution of a new prior. What
is needed is the inherited logarithmic Hessian bound

    Hess log M_i>=-Gamma^(-1),
    grad log M_i=g_R+theta(g_i-g_R),                 (T2)

because both log R and log P_i have that same lower Hessian bound.

Changing variables in the ORIGINAL finite-shift integrals gives

    int R exp(theta z_i^+)
       =int R(y)[M_i(y-h)/M_i(y)]dy,

and the reverse-shift counterpart. Therefore

    Q_i^theta
      :=(1/2)int R[M_i(y+h)/M_i(y)+M_i(y-h)/M_i(y)-2]
       =(theta/2)(D_i^theta+C_i).                  (T3)

In detail, after y is replaced by y-h the integrand becomes
`R(y)[R(y-h)/R(y)]^(1-theta)[P_i(y-h)/P_i(y)]^theta`.
This is exactly M_i(y-h)/M_i(y), including the factor with exponent
1-theta. Dropping that factor would destroy T3.

Apply GFC's scalar entropy Young inequality to theta z. The exact
reverse-shift change of variables still supplies the factor m, so

    |C_i|<=eta D_i^theta+4K_h/(eta theta),
    0<eta<=1.

In particular,

                    Q_i^theta<=theta D_i^theta+2K_h.             (T4)

## 3. A defective Fisher bridge with explicit theta dependence

Write s_j=h.g_j, s_R=h.g_R, and

    V_h=int R sum_j alpha_j(s_j-s_R)^2.

Gaussian log-semiconvexity T2 and cosh(x)>=1+x^2/2 imply

    Q_i^theta>=exp(-b/2)/2
                         int R[s_R+theta(s_i-s_R)]^2
                                      -(1-exp(-b/2))E.           (T5)

Let S_theta be the sum of the two squared integrals in T5. The same
weighted-mean identity as in IBC gives

    sum_j alpha_j(s_j-s_R)^2
                     <=(p/a)sum_i(s_i-s_R)^2<=2p sum_i(s_i-s_R)^2.

Since `theta(s_i-s_R)=[s_R+theta(s_i-s_R)]-s_R`, this yields

    theta^2 V_h<=4p S_theta+8p int R s_R^2
                               <=4p S_theta+8p bE.              (T6)

The last inequality is the SAME-prior Gaussian identity
`int R s_R^2=-int R h^T Hess(log R)h<=bE`.

Multiply the sum of T4 by p, use the nonnegative base reserve in T1,
and combine T5--T6. The result is

    D^theta >=theta exp(-b/2)V_h/8
       -(p/theta)[b exp(-b/2)+2(1-exp(-b/2))+4b]E.   (T7)

In particular, for b<=1,

    D^theta>=theta exp(-1/2)V_h/8-(6p/theta)bE.       (T8)

Thus the Fisher fraction is proportional to theta. The displayed
defect has an explicit inverse-theta factor; no uniformity as theta
tends to zero is asserted. At theta=1 this recovers IBC's finite bridge.

## 4. Bounded original rows and the full small-mark current

For each true mark, keep the actual posterior coefficient arrays
N_j=(q_j mu_j)*g_Gamma and A_j=N_j/P_j in [lambda,Lambda]. The three
rows may differ, but each is increment-even. Consider the completed
tempered current

    J_h^theta=(1/2)int R {
        a A_*[exp(z_*)+exp(z_*^-)-2]
       +(p/theta)sum_i A_i[exp(theta z_i)+exp(theta z_i^-)-2] }.
                                                               (T9)

The rational-height source completion supplies this form in its own
application; TGF does not substitute it for an unrelated physical
current. Its linear logarithmic part is IDENTICAL to the one in IBC,
because division by theta cancels the linear Taylor factor.

Let Delta=Lambda-lambda. If Delta>0 set

    eta=min(1,lambda/(2Delta)),
    C_sm(theta)=2Delta[1+4/(eta theta)].

IBC's coefficient bounds
`|Abar-A_*|<=2p Delta`, `|Abar-A_i|<=Delta`, Gaussian second-difference
positivity and the tempered C_i bound above give

    J_h^theta>=(lambda/4)D^theta-p C_sm(theta)bE.     (T10)

The base C_* costs only 4K_h/eta, whereas each color costs
4K_h/(eta theta). Bounding their sum by the displayed C_sm is valid
for theta<=1. If Delta=0, the exact identity is
`J_h^theta=(lambda/2)D^theta`, with C_sm=0.

For b<=1, T8 therefore yields

    J_h^theta>=lambda theta exp(-1/2)V_h/32
                  -p[C_sm(theta)+3lambda/(2theta)]bE.            (T11)

## 5. Large marks keep their incoming gain

There is also a pointwise lower bound valid at EVERY displacement:

    J_h^theta>=-(2p/theta)c_rate E,
    c_rate=Lambda log(Lambda/lambda)-Lambda+lambda.  (T12)

To prove it, consider one oriented shift. Let theta_*=1 and
theta_i=theta, b_j=alpha_j/theta_j, and S=sum_j b_j=a+2p/theta.
The constraint sum_j alpha_j z_j=0 and weighted AM--GM give

    sum_j b_j A_j exp(theta_j z_j)
                 >=S prod_j A_j^(b_j/S).

Subtract sum_j b_j A_j. Taking A=A_*, the geometric mean equals

    A exp[(p/(theta S))(log(A_0/A)+log(A_1/A))].

Using exp(s)>=1+s gives a lower bound
`-(p/theta)sum_i[A_i-A-A log(A_i/A)]`, and each scalar deficit is
at most c_rate. The reverse shift has the same bound. This proves T12
while retaining the original incoming gain. An independent bound on
the sender loss would have an order-one base term and would not prove
T12.

For h=Lw, kappa=||Gamma^(-1/2)L|| and
`V_L=int R sum_j alpha_j|L^T(g_j-g_R)|^2`, integrate T11 on
|w|<=1/kappa and T12 over its complement. The complete stable result is

    J_full^theta>=c_theta kappa^(sigma-2)V_L
                                      -p C_theta kappa^sigma E, (T13)

where valid constants are

    c_theta=lambda theta exp(-1/2)|S^(d-1)|/[32d(2-sigma)],
    C_theta=|S^(d-1)|[C_sm(theta)+3lambda/(2theta)]/(2-sigma)
                            +2|S^(d-1)|c_rate/(sigma theta).

Every small and large original mark is present. At fixed theta these
are structural constants. The adverse part has an integrable
min(kappa^2|w|^2,1) majorant.

## 6. Covariance copy, convergence, and the exact application gate

For the actual kinetic Gaussian covariance in IBC, choose its amplitude
small enough relative to c_theta. The exact negative copy Fisher is
then absorbed as in IBC, leaving a lower clock of the form

    dE/dt >=[nonnegative Fisher]-p Gamma_theta E/(T-t),             (T14)

provided T9 is indeed the completed source current of the proposed
weighted law. The same original source and any literal removal terms
must be added separately. This is not a theorem about arbitrary fields
merely having a small unweighted jump energy.

The finite-shift proofs use ordinary absolutely convergent integrals
under fixed positive comparable-prior padding and compact source
priors. In that case all logarithmic density-ratio derivatives are
bounded, and T9 has a full C min(|w|^2,1) majorant. For general finite
priors, the estimates hold first on paired annuli and then in the
extended observation-integrated sense: T10 and T12 bound the negative
part integrably, and the nonnegative reserve is retained by Fatou.
If the actual application has bounded positive Gaussian-backprojected
weak tests, its own complete source pairing supplies the ordinary
full-tail interpretation; no separate divergent gain/loss is subtracted.

The new identity T3 supplies the finite rational Fisher interface, with
its theta dependence stated explicitly. It does not pay the modification
caused by subtracting a plateau from a rational height weight, and does
not overcome the inherited polynomial-height versus logarithmic-phase
fine-face tradeoff. Those remain separate native obligations.
