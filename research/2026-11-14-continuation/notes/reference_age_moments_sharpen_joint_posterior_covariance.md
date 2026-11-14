# Exact reference-age moments sharpen the joint posterior covariance

Date: 2026-11-14 UTC. Author: /root.
Abbreviation: **RAG**, version 1.
Status: auxiliary kernel calculation and native covariance corollary;
exact-file audit requested. No spatial current sign is asserted.

KLP-C deliberately retained the true posterior age expectations. They
have a useful deterministic lower bound stronger than simply using the
smallest age. In dimension one this improves the W covariance power;
in dimension two it supplies an additional logarithm. The covariance
remains joint linear covariance at F, not conditional covariance at an
exact hidden spatial point.

## 1. Complete age kernels and their exact three regimes

Let p_b be the full d-dimensional isotropic stable density of order
0<sigma<2, with the normalization of IRA/SVS. For 0<a<=1/2 define

    K_a(y)=int_a^infinity p_b(y) db/b,
    m_b=min(b^(1/sigma),1),
    G_(gamma,a)(y)=int_a^infinity m_b^gamma p_b(y) db/b,
    r_a(y)=min(1,max(a^(1/sigma),|y|)),       gamma>0.    (RAG1)

All kernels are positive and every reference age is retained. The
two-sided stable bound gives

    G_(gamma,a)(y)/K_a(y) asymp
       r_a(y)^gamma,                         gamma<d,
       r_a(y)^d [1+log(1/r_a(y))],            gamma=d,
       r_a(y)^d,                             gamma>d. (RAG2)

The comparison constants depend on d,sigma,gamma, not on a or y.

Here is the full calculation. Put rho=a^(1/sigma) and
R=max(rho,|y|). For |y|<=1, K_a(y) is comparable to R^(-d).
On b in [R^sigma,1], the stable density is comparable to b^(-d/sigma).
Thus this portion of G is comparable to

    int_(R^sigma)^1 b^((gamma-d)/sigma) db/b.

The part b>=1 is bounded above and below by positive constants when
|y|<=1. If |y|>rho, the remaining interval [a,|y|^sigma] contributes
at most

    C |y|^(-d-sigma) int_a^(|y|^sigma) b^(gamma/sigma) db
                                      <=C |y|^(gamma-d).

It is absent when |y|<=rho. Combining the three pieces gives
G comparable respectively to R^(gamma-d), 1+log(1/R), or one.
The lower comparisons also hold for R near one because the b>=1
piece was retained. Division by K proves RAG2 in this region.

If |y|>=1, K_a(y) is comparable to |y|^(-d). Since m_b=1 for b>=1,
restricting to b>=|y|^sigma gives G>=c|y|^(-d). The reverse bound
G<=K is immediate. This proves the remaining region and verifies
that no large-age or large-increment tail was removed.

In particular, define

    A_gamma(a)=a^(min(gamma,d)/sigma),       gamma!=d,
    A_d(a)=a^(d/sigma)[1+log(1/a)].                    (RAG3)

Then

    G_(gamma,a)(y)/K_a(y)>=c A_gamma(a) for every y.   (RAG4)

For gamma=d, monotonicity of r^d[1+log(1/r)] on 0<r<=1
uses d>=1; the constant absorbs the factor 1/sigma in the logarithm.
The other regimes are immediate monotonic powers.

## 2. What the age disintegration actually permits

In the exact IRA experiment the latent reference age B has prior
db/b and Y has density p_b. Once Y=y and the remaining phase,
source, color and Gaussian variables are fixed, its conditional law
is exactly

    P(B in db | Y=y, remaining variables)
                      =p_b(y) db/[b K_a(y)],  b>=a.  (RAG5)

Every other original weight is independent of the reference age at
this conditioning: g(V), k(W), h(F), the actual source law and the
observation relation all retain their prescribed values. Therefore

    E[m_B^gamma | remaining observed or mixed variables]
                                                   >=c A_gamma(a) (RAG6)

under any positive mixture whose additional weight does not depend
on B after Y is fixed. This includes the original posterior, either
immutable color, and the SAME squared-loss weighting at fixed F.
This is an age-moment statement, not a claim that arbitrary phase
reweighting preserves KLP's covariance theorem.

An old-cohort restriction depending on h_B would change RAG5.
Accordingly the covariance consequence below uses YRS's actual
buffer, where ALL source cohorts are old for ALL reference ages.
It does not insert RAG6 into an age-selected subpopulation without
checking its new conditional age law.

## 3. Stronger complete native covariance in the buffered fine strip

Use the original subexponential IRA terminal weight, a=A tau with
fixed structural A, and the source geometry b_birth<T_-. By YRS13
there is a structural delta_0>0 such that, for tau<=delta_0, every
cohort has age at least h_B for every B. Also require A tau<=1/2.

KLP-C proves finite joint second moments and, after each fixed-age
and Gaussian disintegration, the Loewner bound

    Cov((W,V)|F,B,Z)
        >=c diag(m_B^2 Id,
                       tau^(2/(sigma+1))m_B^(2/(sigma+1)) Id).

The same conclusion holds per immutable color and on YRS's
unchanged full squared-loss posterior. Total covariance, followed
by RAG6 at gamma=2 and gamma_v=2/(sigma+1), now gives

    Cov((W,V)|F)
        >=c diag(A_2(A tau) Id,
                 tau^(2/(sigma+1))A_gamma_v(A tau) Id). (RAG7)

This is a FULL block matrix inequality, including mixed directions.
It remains valid at every independent Gaussian floor. No refitting
of the posterior or selection of a new physical law has occurred.

Up to constants depending on fixed A, the W entry has the following
explicit scales:

| Dimension | W covariance lower scale |
|---|---|
| d=1 | tau^(1/sigma) |
| d=2 | tau^(2/sigma) log(e/tau) |
| d>=3 | tau^(2/sigma) |

The V entry is:

| Regime | V covariance lower scale |
|---|---|
| d=1, 0<sigma<1 | tau^(1/sigma+2/(sigma+1)) |
| d=1, sigma=1 | tau^2 log(e/tau) |
| d=1, 1<sigma<2 | tau^(2/sigma) |
| d>=2 | tau^(2/sigma) |

For Y=W-V the block form implies the sum of its W and V lower
scales. In particular the W entry alone gives a uniform lower
covariance for Y with the first table's scale.

On the squared-loss measure the unnormalized version reads, for
any vectors c,e and any scalar center q,

    int (I-u(F))^2 |c.W+e.V-q|^2 dN(.|F)
       >=c_0 int (I-u(F))^2 dN(.|F)
           [A_2(A tau)|c|^2
            +tau^(2/(sigma+1))A_gamma_v(A tau)|e|^2].   (RAG8)

This follows from the covariance of the normalized loss measure
when its mass is positive; otherwise it is trivial. It avoids any
division by small risk in applications.

## 4. Limits of the improvement

The better second moments may be contributed by a small posterior
fraction of larger reference ages. RAG7 therefore does not prove a
slab bound at the square root of these larger covariance scales.
The KLP slab and inverse-energy statements retain their own stated
component scales unless a separate argument improves them.

Likewise full linear covariance of (W,V) does not imply a lower
bound for Cov(V|W,F) or Cov(V|X,F). A nonlinear graph may have
nondegenerate joint linear covariance and zero conditional variance.
One cannot insert RAG7 as a pointwise ellipticity coefficient in
an exact-hidden-position moment equation.

This note quantifies the actual age weights that were previously
left inside the posterior expectation. It does not pay the signed
spatial flux in RFM or the RKR terminal reaction. The next useful
test is an integrated pressure or covariance identity that uses
the exact complete-output matrix, with all moment currents kept.

Exact dependencies: KLP-C `a7a566c80d48cfb935fe9569a5088f5bc1c23a1c`
and audit `3b6ee11674496a34c9dbac5547489e074749b5d2`;
YRS `35035b6e14077793112b1d2b518ef18bf0f5a2cc` and audit
`0d9c9b0c3e7ed02cbf394e03b4b7ee7397345fce`;
IRA `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`.
The elementary full-tail integration RAG2 and the deterministic
covariance scales RAG7--8 were derived here by /root.
