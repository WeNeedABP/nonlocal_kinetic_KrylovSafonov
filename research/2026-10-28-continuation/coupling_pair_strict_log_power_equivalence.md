# Strict projective log-radius and small-power barriers

Date: 2026-10-28. Author: /root/final_coupling_audit.
Status: proved conditional equivalence for smooth angular generator
barriers. It constructs neither a qualifying angular profile nor a
coupling process at singular selected rates. The unrestricted target is
unchanged and unresolved.

Dependencies: PCS (`coupling_pair_shift_synchronous_residual.md`), PPB
(`coupling_pair_projective_boundary.md`), and optionally PSR
(`coupling_pair_shift_reflection_remainder.md`). All symbols below use
their normalizations. Fix sigma in (0,2), lambda>0, Lambda>=lambda;
p=1+sigma, beta=1/p,

    S(z)=(1+|z|^(2p))^(1/(2p)),
    theta(z)=z/(1+|z|^p)^(1/p).

The angular endpoints -1 and 1 are identified. Let psi be a real C2
periodic function on this circle and put

    H(z)=log S(z)+psi(theta(z)),
    h_+(z,eta)=H(z+S(z)eta)-H(z),
    h_-(z,eta)=H(z-S(z)eta)-H(z),
    Q_H=(h_++h_-)/2.

This H is the finite-ratio part of log R+psi(theta). Its deterministic
radial-clock derivative is

    D_H(z)=b_0(z)+b_1(z)psi'(theta(z)),

where b_0,b_1 are the bounded functions in PPB2. Define, for finite u,

    delta=(z-u)/S(z),
    A_H(z,u)=(lambda 2^sigma/sigma)|delta|^(-sigma)
                       [H(u)+H(2z-u)-2H(z)].

At u=z this expression is defined to be zero, the continuous extension;
its generator implementation is simply to omit the selected channels.
The PCS safe log operator is

    L_H(z,u)=D_H(z)
       +(Lambda-lambda) integral (Q_H)_+ |eta|^(-1-sigma)deta
       +A_H(z,u).                                      (SLP1)

For PSR add

    lambda 2^sigma integral min(Q_H,0) m_delta(eta)deta,  (SLP2)

where m_delta is |eta|^(-1-sigma) times the bracket in PSR3. It lies
between zero and |eta|^(-1-sigma). At delta=0 use m_0=0. A separate
reflection-only action has A_H=0 and m=|eta|^(-1-sigma); a synchronous
action has A_H=m=0. Either or both may be admitted.

All these log integrals converge absolutely. Near eta=0, centered
increments are O(eta^2). At infinity their positive parts grow at most
logarithmically. For fixed finite z the negative parts are bounded.
In particular no log singularity at a vanishing physical radius occurs
inside a finite-ratio chart, where Y has been normalized to 1.

## 1. Exact statement

In either the PCS or PSR action family, the following statements are
equivalent:

(i) There exist a periodic C2 psi and epsilon>0 such that for every
finite z an admitted action satisfies L_H(z,action)<=-epsilon.

(ii) There exist alpha in (0,min(1,sigma)), a strictly positive periodic
C2 f, and epsilon_alpha>0 such that the corresponding safe generator
of F=R^alpha f(theta), divided by R^(alpha-sigma), is at most
-epsilon_alpha at every nonzero state, for an admitted state-dependent
action. At Y=0 the bounded-target action is interpreted directly as
the two selected destinations (0,0) and (0,2W), as in PPB3.

The implication (i)=>(ii) uses f=exp(alpha psi), for every sufficiently
small positive alpha. A Borel action can be chosen from finitely many
fixed finite targets and any admitted no-selection actions on a compact
ratio interval, and one fixed finite target outside that interval.
These are generator inequalities only; selected rates still require a
stopped/truncated process construction and a paid limit before use in
the original PDE problem.

## 2. Power implies log without a remainder estimate

Given (ii), set psi=alpha^(-1)log f. Dividing its normalized power
generator by f(theta(z)), the deterministic term is exactly alpha D_H.
The centered power increment is

    Q_alpha=[exp(alpha h_+)+exp(alpha h_-)-2]/2.

Since exp(x)>=1+x,

    Q_alpha >= alpha Q_H.

Both maps x->x_+ and x->min(x,0) are nondecreasing and positively
homogeneous. Multiplying by the nonnegative residual or reflection
weights preserves the corresponding inequality. The selected two-point
increment obeys the same exponential inequality. Consequently, for
each identical action,

    (normalized power generator)/f(theta) >= alpha L_H. (SLP3)

Use the action witnessing (ii). Then

    L_H <= -epsilon_alpha/(alpha max f).

This proves (i). Notice that the favorable-reflection term does not
reverse the comparison: min(Q_alpha,0)>=alpha min(Q_H,0).

## 3. Uniform expansion on compact ratio intervals

Fix Z<infinity. For any fixed finite target u, the normalized power
generator divided by alpha f(theta) converges to L_H(z,u), uniformly
for |z|<=Z as alpha decreases to zero. The same is true for either
no-selection action.

Here are the required uniform bounds. On a fixed compact z interval,
for |eta| small, h_+=O(eta), h_-=O(eta), and
h_++h_-=O(eta^2), with uniform constants. Thus

    |Q_alpha-alpha Q_H| <= C alpha^2 eta^2.

For |eta| bounded away from zero, h_+ and h_- are bounded below
uniformly and bounded above by C+log(1+|eta|). Taylor's formula gives
an integrable majorant

    C alpha^2 [1+log^2(1+|eta|)](1+|eta|)^alpha_0

for any fixed alpha_0<sigma. The positive-part and negative-part maps
are 1-Lipschitz, while 0<=m_delta<=|eta|^(-1-sigma), so these estimates
also prove uniform convergence of both integral terms, independently
of the reflection bracket. For the selected term near z=u, use the
C2 expansion of exp(alpha H) and H on the compact interval containing
u, z, and 2z-u. The numerator remainder is O(alpha^2|z-u|^2), hence
division by |z-u|^sigma still gives uniform convergence because sigma<2.

The log expression for a fixed action is continuous in z, including
z=u. For PSR, continuity follows by dominated convergence, with the
same small-mark and tail bounds; the bracket converges almost
everywhere when delta changes. At delta=0 it converges to zero.

Under (i), each z in [-Z,Z] therefore has a fixed action that works
with margin epsilon/2 on a neighborhood. A finite subcover supplies
finitely many actions and a common positive-alpha threshold. Taking
the first working action gives a Borel selector and, throughout the
compact interval, a negative normalized power margin of order alpha.

## 4. Uniform far-tail control pays the noncommuting limits

Fix one finite target u_0, for example zero. There is a constant C,
depending on psi and the fixed structural parameters but not on z or
alpha in (0,alpha_0], such that the nonselected safe power terms,
after division by f(theta), are bounded above by C alpha, for all z.
The reflected term can be discarded because it is nonpositive.

For completeness, the uniform integral estimate uses

    sup_z S(z)|H'(z)| < infinity,
    sup_z S(z)^2|H''(z)| < infinity.

These follow directly from the displayed S and theta and bounded
C2 norms of psi. For |eta|<=a with a fixed sufficiently small constant,
S(z+S(z)eta) is comparable to S(z), so the centered power increment
is bounded above in absolute value by C alpha eta^2. Outside that
small interval use

    H(z+S(z)eta)-H(z) <= C+log(1+|eta|).

Positive increments are at most
C alpha[1+log(1+|eta|)](1+|eta|)^alpha_0. Negative increments can be
discarded for an upper bound on the positive centered increment.
These bounds are uniformly integrable against |eta|^(-1-sigma).
The deterministic term is alpha D_H and is likewise bounded.

For |z| sufficiently large put

    r_1=exp(H(u_0)-H(z)),
    r_2=exp(H(2z-u_0)-H(z)).

There are fixed A,B,c_0,C_0>0 such that

    r_1<=A/S(z),    r_2<=B,
    c_0<=(lambda 2^sigma/sigma)|delta|^(-sigma)<=C_0.

Consequently the selected contribution is at most

    -c_0[1-exp(-alpha log(S(z)/A))]+C alpha.              (SLP4)

Choose L_0 so large that c_0 L_0/2 exceeds the sum of all positive
C constants by at least one. Then choose Z with log(S(z)/A)>=L_0
for |z|>=Z, and restrict alpha<=1/L_0. Since

    1-exp(-alpha L_0)>=alpha L_0/2,

(SLP4) and the preceding estimates give an upper bound at most
-alpha throughout |z|>=Z. The same bound holds at the glued endpoint
by the direct boundary formula, or by taking its continuous power
limit. This argument does not Taylor-expand the far-target term
uniformly in z; it keeps that term exact and therefore pays the
exponentially thin layer identified in PPB4.

Combining this tail estimate with the compact finite-cover argument
proves (i)=>(ii). A lower bound for f supplies a strictly positive
normalized power margin independent of the state.

## 5. What remains open

The theorem reduces the smooth homogeneous generator-barrier search
to a strict controlled log-radius inequality. It does not assert that
such a periodic C2 psi exists at arbitrary contrast. A numerical
collocation output, even with a positive finite-grid margin, does not
verify (i) or (ii). Nor does either generator formulation by itself
pay construction of the singular-rate coupling or its use under
arbitrary raw measurable dependence in the target equation.

The next executable mathematical action is to construct or obstruct
a periodic C2 psi satisfying (SLP1), optionally with (SLP2), at fixed
sigma and contrast, and then verify all ratios with analytic bounds.
