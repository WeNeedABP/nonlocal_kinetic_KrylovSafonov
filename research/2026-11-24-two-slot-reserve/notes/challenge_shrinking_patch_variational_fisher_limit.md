# Uniform source-value and Fisher limits for a shrinking rare patch

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **SPF38**, version 1.
Status: written joint-limit lemma; independent audit pending.
This treats continuous priors directly. It does not replace a
p-dependent prior by atoms at a fixed p.

## 1. Setting and exact assertions

Let p tend to zero, k=p^(-a) with fixed 0<a<1, and
Gamma_p=p Sigma, where Sigma ranges in a fixed compact set of
positive definite n-dimensional matrices.

Let mu_p be finite nonnegative priors of fixed bounded mass M.
Assume they converge vaguely, uniformly in any additional declared
compact parameters, to a finite atomic measure

    mu_*=sum_(j=1)^J theta_j delta_(z_j), theta_j>0.

Mass may escape to infinity; it will be controlled by the colored
Gaussian tail, not by a moment assumption on mu_p.

Let a single native feature v_p satisfy 0<=v_p<=1 and be supported
in B_(rho_p)(z_r), with rho_p ->0. Put

    nu_p=mu_p restricted to B_(rho_p)(z_r),
    m_p=nu_p(1), b_p=k m_p ->b>0,
    (1/m_p)int v_p^2 dnu_p ->1.                     (1)

Assume p|log m_p| ->0, as holds when m_p is comparable to 1/k.
All convergences may be uniform in the declared compact parameter
set. No lower density or local small-ball estimate is assumed.

Define the ACTUAL single-slot quadratic source objective

    Q_p=c inf_(0<=s<=v_p)
        {N_p(s)+k int(v_p-s)^2 dmu_p},
    c=(k+1)/k,
    N_p(s)=int P_p^(1-p) A_s^p,
    P_p=K_(p Sigma)mu_p,
    A_s=K_(p Sigma)(s^(2/p)mu_p).

Let s_p be its unique optimizer and R_p=A_(s_p)/P_p. Put

    A(Sigma)=sum_j theta_j
            exp[-|z_j-z_r|_(Sigma^-1)^2/2],
    s_*=b/[A(Sigma)+b].                              (2)

Assume A is bounded below by a positive constant on the parameter
set. Then

    Q_p -> A b/(A+b),                                (3)
    [(1/m_p)int s_p^2 dnu_p]^(1/2) ->s_*,
    [(1/m_p)int s_p^(2/p) dnu_p]^(p/2) ->s_*.         (4)

Moreover s_p tends to the constant s_* in normalized source L^2.

The output power converges in the ACTUAL base-output L^1 sense:

    int P_p |R_p^p
          -s_*^2 exp[-|y-z_r|_(Sigma^-1)^2/2]|dy ->0. (5)

Finally the complete scaled Fisher matrix has the limit

    p^2 int P_p R_p^p
              (grad log R_p) tensor (grad log R_p)
       ->s_*^2 sum_j theta_j exp[-|z_j-z_r|_(Sigma^-1)^2/2]
          [Sigma^-1(z_r-z_j)] tensor
          [Sigma^-1(z_r-z_j)].                       (6)

The harmless c(1-p) factor may be included in (6).
In particular p times the QSE physical Fisher is obtained by
contracting the right side with the chosen physical map.

## 2. Gaussian power coefficients converge without density regularity

For a trial source s supported in the rare ball, write

    S_p(s)=[(1/m_p)int s^(2/p)dnu_p]^(p/2).

The Gaussian maximum and minimum over that ball give

    A_-(p,Sigma) S_p(s)^2
           <=N_p(s)<=A_+(p,Sigma) S_p(s)^2,           (7)

where A_+/- depend on mu_p and the ball, but NOT on s.
One may take

    A_+/-=m_p^p int P_p^(1-p) K_(pSigma)(y-z_r)^p
            exp[+/-C rho_p |y-z_r|+/-C rho_p^2]dy,

with sufficiently large uniform C and with the lower signs
made weaker if necessary. These are direct pointwise Gaussian
bounds before any asymptotic passage.

We claim

    A_-(p,Sigma), A_+(p,Sigma) -> A(Sigma).            (8)

Fix disjoint small bounded neighborhoods E_j of the finite limiting
atoms. Gaussian convolution at variance p and vague convergence
give P_p(E_j)->theta_j, once the neighborhood boundaries avoid the
atoms. The convergence is uniform for the declared families.

For the lower bound, use the exact Gaussian maximum
P_p<=M K_(pSigma)(0). On each bounded E_j this implies

    P_p^(1-p) K_(pSigma)(y-z_r)^p
       >=P_p M^(-p)
                      exp[-|y-z_r|_(Sigma^-1)^2/2].   (9)

For the upper bound on E_j, use Hölder:

    int_(E_j)P_p^(1-p)
                   <=P_p(E_j)^(1-p)|E_j|^p,

and bound the Gaussian power there by its maximum.
The factors m_p^p, K_(pSigma)(0)^p and |E_j|^p tend to one.
The remaining bounded output region outside these neighborhoods
has P_p mass tending to zero and is handled by the same Hölder
bound.

The unbounded output region cannot simply be discarded when prior
mass escapes. Instead apply Hölder to its colored Gaussian factor.
For R large,

    int_(|y-z_r|>R)P_p^(1-p)K_(pSigma)(y-z_r)^p
                         exp(C rho_p |y-z_r|)
                      <=C exp(-c R^2),              (10)

uniformly in small p. Indeed raise the extra exponential to 1/p
inside the Gaussian integral, complete the quadratic, and then
take its p-th power. The prior factor is at most M^(1-p).
Uniform ellipticity of Sigma supplies fixed positive c.

Let p tend to zero, shrink the E_j, and then let R grow.
Equations (9)--(10) prove (8). Thus (7) is a uniform trial-source
sandwich, including extremely irregular or atomic mu_p.

## 3. The exact source optimization collapses to one scalar

For a trial source let

    r_p=[(1/m_p)int s^2dnu_p]^(1/2),
    u_p=[(1/m_p)int v_p^2dnu_p]^(1/2).

Power means give S_p(s)>=r_p, and the reverse triangle inequality
in L^2 gives

    k int(v_p-s)^2dnu_p>=b_p(u_p-r_p)^2.             (11)

Consequently every trial objective is at least

    A_- r_p^2+b_p(u_p-r_p)^2.                        (12)

Its scalar minimum tends to A b/(A+b). Conversely the admissible
trial s=t v_p has S_p(s)<=t and penalty
b_p u_p^2(1-t)^2. Taking t=b/(A+b), (7) supplies the matching
upper limit. This proves (3).

The scalar quadratic in (12) is uniformly strictly convex, so
the optimizer's r_p tends to s_*. Any fixed difference between
S_p(s_p)^2 and r_p^2 would create a fixed positive excess in (7),
contradicting the matching value limits. This proves both limits
in (4), and also

    N_p(s_p)->A s_*^2,
    k int(v_p-s_p)^2dnu_p ->b(1-s_*)^2.             (13)

Equality in the L^2 reverse-triangle bound is asymptotically forced.
Since v_p tends to one in normalized L^2, this implies that the
normalized source mean tends to s_* as well. Combining mean and
second moment proves normalized L^2 convergence of s_p to s_*.

This proof uses the actual source minimizer. It does not suppose
that a constant source is exactly optimal at finite p.

## 4. Output-power convergence

On every fixed bounded output set, the Gaussian lower bound and
P_p<=M K_(pSigma)(0) give

    R_p(y)^p
       >=m_p^p S_p(s_p)^2 M^(-p)
          exp[-|y-z_r|_(Sigma^-1)^2/2-o(1)].

The error is uniform there. By (4), the right side tends to

    g(y)=s_*^2 exp[-|y-z_r|_(Sigma^-1)^2/2].

Also int P_p R_p^p tends to int g dmu_* by (13),
and int P_p g tends to that same value by vague convergence and
the decaying Gaussian tail. The negative part of R_p^p-g
therefore tends to zero on bounded output sets, while the Gaussian
tail of g is uniformly negligible. The equality of the two total
masses then proves (5).

The argument does not require pointwise convergence of P_p or a
bound on its differential entropy.

## 5. The Fisher matrix and actual posterior means

Let E_col[Z|y] and E_base[Z|y] denote the two actual Gaussian source
posterior means. The Gaussian score identity is

    p grad log R_p
        =Sigma^-1(E_col[Z|y]-E_base[Z|y]).            (14)

Every colored source lies in B_(rho_p)(z_r). Thus
|E_col Z-z_r|<=rho_p pointwise.

The base source may have no finite first or second moment. This
does not obstruct the following exact estimate: under the base
joint law, Y=Z+sqrt(p Sigma)N. Hence

    int P_p |E_base[Z-Y|Y]|^2
                           <=p tr(Sigma) M.         (15)

The conditional expectation is of the integrable Gaussian noise
Z-Y, not of an assumed integrable unweighted source Z.
The actual posterior source mean can equivalently be defined as
Y+E[Z-Y|Y].

Since 0<=R_p^p<=1, (14)--(15) show that the scaled score in its
weighted L^2 norm differs by o(1) from Sigma^-1(z_r-y).
A uniform weighted second-moment bound makes the cross terms
legitimate. One direct bound is, for large R,

    int_(|y-z_r|>R) P_p R_p^p |y-z_r|^2
                                 <=C exp(-cR^2).    (16)

To prove (16), apply Hölder to P_p^(1-p) A_s^p |y-z_r|^2.
The second factor is the p-th power of a colored Gaussian integral
containing |y-z_r|^(2/p). Gaussian completion handles the source
ball error, and for large radius the exponent
2 log r-c r^2 is negative quadratic. This gives the uniform tail
in (16), without a moment of mu_p.

Now use (5) on bounded output sets and (16) on the tail.
Vague convergence of P_p then proves (6).

## 6. Covariance derivatives and the reference-history interface

For a smooth covariance parameter xi with Gamma_p=p Sigma(xi),
the exact Gaussian variation of the optimized source value is

    partial_xi Q_p
      ={c p(1-p)/2}int P_p R_p^p
         grad log R_p . [p partial_xi Sigma] grad log R_p.

The source variation cancels by the envelope theorem. Equation (6)
therefore gives, uniformly on compact parameter sets,

    partial_xi Q_p
       ->(1/2) partial_xi Sigma :
           s_*^2 sum_j theta_j e^(-|z_j-z_r|_(Sigma^-1)^2/2)
                 [Sigma^-1(z_r-z_j)]^tensor2
       =partial_xi [A b/(A+b)],                      (17)

when b is fixed with respect to xi.

This is the relevant joint p->0 statement for a shrinking continuous
rare source packet. Its physical spread may be much larger than
sqrt(p); only the shrinking support and mass/fidelity hypotheses
are used.

For the actual RPH/RPF reference histories, the rare positive
feature is confined to a shrinking patch, and the mass is comparable
to 1/k with own values tending to one. Verifying those uniform
hypotheses and separating the far same-color spectator still
requires the explicit history bookkeeping. The present lemma
does not silently identify the entire balanced color0 slot with
a single isolated rare patch.

In particular, it supplies a rigorous alternative to a fixed-p
weak atomic approximation. Full complementary current, the
amplitude-average selection on the SAME reference law, the far
spectator, and actual raw selection remain separate interfaces.

