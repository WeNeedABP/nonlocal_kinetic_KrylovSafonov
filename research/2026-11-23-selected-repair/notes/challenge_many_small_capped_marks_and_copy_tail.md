# Many small capped marks: a fixed coarse covariance and a paid bad tail

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **MSC37**.
Status: proved observer concentration, uniform moments, and literal-copy
bad-covariance bound; conditional transfer of a nonlinear current premise.
No such complete nonlinear current premise is asserted here.

## 1. Sources and exact fixed-parameter observer

Read CFC35 `9b4d41fb047eb8281481c3d0de39505b6f4ad87a`, IPS37
`c103119baed43cb1f5f2a570e81fc4090db1ed8b`, LCP37
`a2e3c5c89d39451b0cd822ef9924c5cdfd30816e` with audit
`612349b9505415a011b59265dcf83e711ced410a`, and PJB37
`9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1` with audit
`8065e3180dd401802d07fc6f751b1baa73341a6e`.
This note supplements their fixed-cap formulas; none is modified.

Put beta=sigma/2 in (0,1) and
nu_beta(da)=beta a^(-1-beta)da/Gamma(1-beta). Fix a normalized
mean parameter epsilon>0 and a cap amplitude 0<A<=epsilon. Set

    c_*=epsilon A^(beta-1), c_obs=c_* p^beta,
    cap_(T,p)(s,a)=min(a,p A(T-s)^(1/beta)).                 (M1)

The physical law is selected only AFTER these parameters. Its
independent future Poisson observer has intensity c_obs ds nu_beta(da)
and covariance contribution cap_(T,p)(s,a)L_sL_s^T, where
L_s=((T-s)I,I)^T in fixed terminal free coordinates. Substituting
a=p b gives the exact coupling Gamma_p(t)=p Gamma_*(t), with
normalized intensity c_* and cap min(b,A(T-s)^(1/beta)).
Every boundary copy remains literal; no retained future mark is
resized when differentiating t.

For tau=T-t, let

    D_tau=diag(tau^(1+1/(2beta))I,tau^(1/(2beta))I),
    G_A=D_tau^(-1) Gamma_*(t) D_tau^(-1),
    ell_r=(rI,I)^T, 0<r<1.

Its one-time law is independent of tau and is exactly

    G_A = int_0^1 int min(b,A r^(1/beta)) ell_r ell_r^T N_*(dr,db),
    intensity(N_*)=c_* dr nu_beta(db).                      (M2)

Only one-time statements are used below. No simultaneous pathwise
good-covariance event over an entire calendar interval is claimed.

## 2. Mean, bounded jumps, and compact-band probability

Direct integration gives

    int min(b,B)nu_beta(db)=B^(1-beta)/Gamma(2-beta),
    E G_A=epsilon M_beta,
    M_beta=[Gamma(2-beta)]^(-1)
                     int_0^1 r^(1/beta-1)ell_r ell_r^T dr.  (M3)

The scalar two-by-two block of M_beta is

    beta/Gamma(2-beta) *
       [[1/(1+2beta),1/(1+beta)],[1/(1+beta),1]],

tensored with I. It is strictly positive definite. Thus making
A smaller does NOT collapse the mean coarse covariance.

Every normalized matrix jump has norm at most 2A. Also

    int min(b,B)^2nu_beta(db)
                         =2 B^(2-beta)/[(2-beta)Gamma(1-beta)].

Each matrix entry therefore has Poisson variance at most
C_beta epsilon A. For a centered bounded-jump Poisson integral,
the exponential formula and
e^x-1-x<=x^2/[2(1-|x|/3)] for |x|<3 give its Bernstein
bound. Apply this to the three scalar block entries of G_A.
Since the smallest eigenvalue of M_beta is positive, the event

    E_A={ (epsilon/2)M_beta <= G_A <= (3epsilon/2)M_beta }

satisfies, for constants depending only on beta and dimension,

    P(E_A^c)<=C exp(-c epsilon/A).                         (M4)

For example take each entry deviation below a fixed beta-dependent
multiple of epsilon, use parameter of order 1/A in its Poisson
exponential bound, and then take the union of those three events.
This proves the displayed exponential scale without a Gaussian
approximation to the Poisson observer.

## 3. Uniform positive and inverse moments

All positive moments obey E||G_A||^m<=C_m epsilon^m uniformly
for A<=epsilon. Indeed each full 2d-dimensional trace jump is
at most 2dA (the scalar two-by-two block trace is at most 2A), and the
Poisson formula with exp(theta tr(G_A)/epsilon) is bounded by
exp(C_d theta exp(2d theta)), using M3 and A/epsilon<=1.

For inverse moments use two separated r windows, for example
I_1=[1/4,1/3] and I_2=[2/3,3/4]. Retain only uncapped marks
b<=a_beta A, where a_beta>0 is smaller than every r^(1/beta)
on these windows. Let S_1,S_2 be their total scalar variances.
The kinetic two-window quadratic form gives

    G_A>=c_beta min(S_1,S_2) I.                           (M5)

This is because r x+v cannot vanish on two disjoint r windows
for a nonzero pair (x,v). Compactness on the unit sphere gives
the fixed constant, and each retained positive mass supplies
the corresponding window's minimum quadratic form.

The Laplace exponent of either S_j satisfies

    Psi(z)>=c epsilon z,               0<z<=1/A,
    Psi(z)>=c epsilon A^(beta-1)z^beta, z>=1/A.             (M6)

For the first bound use 1-e^(-zb)>=c zb on b<=a_beta A.
For the second retain only b<=a_beta/z. Positive Laplace
integration, with q=epsilon z, then yields for every m>0

    E S_j^(-m)<=C_m epsilon^(-m),
    E||G_A^(-1)||^m<=C_m epsilon^(-m).                    (M7)

For clarity, the rescaled exponent is at least c q while
q<=epsilon/A, and at least c(epsilon/A)^(1-beta)q^beta
afterward. It is therefore bounded below by c min(q,q^beta),
which gives an integrable majorant for every negative moment.

Define g(G)=||G^(-1/2)ell_1||^2. Cauchy, M4 and M7 give

    E[g(G_A)^m 1_(E_A^c)]
                  <=C_m epsilon^(-m)exp(-c epsilon/A).     (M8)

The exponent constant has been decreased after taking the square
root. These bounds are uniform in the cap amplitude A.

## 4. The true copy on the bad covariance event

At the current boundary L_t=(tau I,I)^T,

    kappa_p^sigma=||Gamma_p^(-1/2)L_t||^sigma
                          =p^(-beta)tau^(-1)g(G_A)^beta.  (M9)

LCP's theta=1 Fisher-path bound applies to the complete optimized
power copy, floored or unfloored, with any actual finite source
prior of mass M. It proves

    Copy_e(Gamma_p)<=C c_obs kappa_p^sigma M.               (M10)

Our covariance convention adds a LL^T mark, whereas LCP's path
parameter adds 2sLL^T; substituting s=a/2 changes only the fixed
normalization constant in M10. The physical cap is still exactly
p A tau^(1/beta), including every mark above it.

M8--M10 prove the honest bad-covariance debit

    E[1_(E_A^c) Copy_e]
       <=(CM/tau)(epsilon/A)^(1-beta)exp(-c epsilon/A).     (M11)

It is independent of p, e, k, H, and the native stage apart from
their displayed actual-prior mass. In particular the receiving
decision is never conditioned on, or replaced by, a good-only
observer. The same full observer and its bad realizations remain.

## 5. A sharper form of the PJB quadratic cap factor

PJB B17 remains true with A_cap^(beta-1) in place of
min(1,A_cap^(beta-1)), for EVERY A_cap>0. Indeed the global bound
H_beta(x)<=C_beta x^(1-beta) gives the quotient lower bound

    C A_cap^(beta-1)e^t[rho_p+1-e^(-t)]t^(beta-1).

For t<=1 its minimum is a constant times rho_p^beta, and for
t>=1 the remaining factor has a positive lower bound. Thus its
quadratic copy allowance is

    c_obs<=a_0 C_(beta,c) A_cap^(beta-1)p^beta.             (M12)

This is a refinement of that QUADRATIC theorem, not its nonlinear
extension. On E_A the actual normalized cap ratio is at most
C A/epsilon. The right side of M12 is consequently at least
a_0 C (epsilon/A)^(1-beta)p^beta. By M1 the actual intensity is

    c_obs=epsilon^beta(epsilon/A)^(1-beta)p^beta.            (M13)

Hence a fixed sufficiently small epsilon pays the quadratic copy
on the whole good covariance band, uniformly as A decreases.
There is no loss of the coarse band while the bad tail decreases.

## 6. The exact conditional nonlinear transfer

Here is the remaining premise that M11 would help transfer.
Suppose the COMPLETE actual physical current can be allocated as
a nonnegative joint Bregman floor J_(a_0), a remaining error
-Cp kappa_p^sigma N_tilde, and the already paid calendar source
measure. Suppose further that a NONLINEAR same-prior inequality
proves J_(a_0)>=Copy_e on E_A under the allowance M12, with
constants uniform in the intrinsic floor and the actual prior.
Neither assertion is proved by PJB or by this note.

Then J_(a_0)>=0 also off E_A, N_tilde<=C M, and M7--M11 give

    d Zbar_e >= -[C epsilon^(-beta)p^(1-beta)+eta_A]M dt/tau
                                                       -dnu_H,
    eta_A=C(epsilon/A)^(1-beta)exp(-c epsilon/A).            (M14)

The same actual row is used throughout, selected only after the
full raw observer average. No covariance-dependent row is inserted
inside that average. A rough frozen-leading bound alone does not
supply the first allocation premise for the live fields.

The probability and positive-moment bounds keep the coarse face
and UPF/IPS native fine constants uniform as A decreases at fixed
epsilon. For an absolute clock such as M14, a fixed intrinsic
floor error e^p=exp(-L_0) below the coarse-to-fine gap is sufficient;
it need not be made smaller than 1/H. After a genuine uniform
nonlinear comparison, the legal order would be: choose epsilon
and L_0 with a positive coarse gap, choose H large, choose A small
so eta_A H log(CH) is small, then choose p small and the native
classical stage last. If comparison constants depend on L_0 or
other parameters, that dependence must first be checked against
this order; it cannot be hidden by M14.

Version note: the exact first source `d792a49735d10b64a2534d5cfda9f52dbd9f29c0`
is preserved at `../versions/challenge_many_small_capped_marks_and_copy_tail_d792a497.md`.
Independent review requested the explicit dimension factor in the
trace-jump bound. All moment constants already allow that dimension;
no displayed estimate or conditional claim was changed.

The unconditional conclusions here are M3--M11 and the quadratic
refinement M12. The complete nonlinear receiving/copy and rough-
residual allocation remain the mathematical gates.
