# An actual Gaussian-prior diagnostic for the relaxed receiving current

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **GRD37**.
Status: proved second-variation obstruction to an UNDEFECTIVE,
prior-uniform relaxed coercivity estimate. The allowed Cp clock covers
this family. It is not a counterexample to the complete current,
the native selected history, DGI's defect-aware criterion, or the target.

## 1. What is being tested

Read GBF37, exact `5dbd13c471136738fe1439a6da5b4061959399d9`,
with independent root audit
`0679d6fd79ca4ca02fbd9bacde227825ab75d37c`; SNM37,
`19eaa62a448ff388414a736eff1d1e62d92aecd1`; PJB37,
`9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1`, with audit
`8065e3180dd401802d07fc6f751b1baa73341a6e`; and DGI37,
`332f359e6954bc7e5f8a635f168da36dcbecfbbf`, with audit
`319abc5b9ed85fb877ac8f9a1a01f18ec5c65ecd`.

GBF's exact identities remain unchanged. Its G21 was explicitly an
OPEN sufficient condition. This supplement shows that G21 cannot
hold without a defect uniformly over arbitrary actual Gaussian priors
and bounded cap fields after its independent receiving-height relaxation.
The root pointed out that its proposed complete DGI estimate allows a
Cp clock; Section 5 checks that this entire counterfamily fits within
that clock. This qualification is essential.

The example is one-dimensional and uses a finite probability prior on
the real line, not a formal uniform prior or an artificial posterior.
It can serve as one physical velocity fiber, with independent Gaussian
coordinates added in the other directions. It does not construct the
native complementary-cohort birth history or impose its source ledger.

## 2. Exact positive prior, true bounded field, and posterior

Fix 0<p<=1/4, c>=2, k=c/p, m=2/p, M=m-2, and a positive
intrinsic floor e. Choose t_0 and epsilon_0>0 so that

    0<e<t_0(1-epsilon_0)<t_0(1+epsilon_0)<1+e,
    epsilon_0<=1/2.

These choices are fixed before the frequency xi tends to infinity.
Let mu be the centered Gaussian probability of variance S>0 and
let the observer K be Gaussian of variance one. Define the TRUE field

    u_epsilon(z)^k=t_0[1+epsilon cos(xi z)]-e,
    |epsilon|<=epsilon_0.                               (R1)

It is smooth, positive, bounded strictly below one, and has exactly
the receiver u_epsilon(z+w). One may set the other cap feature to
zero, so the algebraic disjoint-support condition is also respected.
No opposite-cohort history or native coarse entrance is asserted.

Put lambda=S/(S+1), omega=lambda xi, and
E_xi=exp(-lambda xi^2/2). The original Gaussian posterior of z
given output y has mean lambda y and variance lambda. Therefore

    P=K mu=N(0,S+1),
    nu=(u_epsilon^k+e)mu=t_0[1+epsilon cos(xi z)]mu,
    f(y)^m=(K nu)(y)/P(y)
           =t_0[1+epsilon E_xi cos(omega y)].             (R2)

This is exactly the GBF optimum, with its actual same-prior source.
Set a=f^(2-m), a_w=a(.+w), B=Ka, and C_w=Ka_w. The
relaxed current is GBF's literal expression

    Bcal_w=int P f^2+(1-p)int P f(.+w)^2
                  -(2-p)int nu B^q C_w^(1-q),
    q=m/(m-1).                                         (R3)

It independently minimizes the receiving effective height at each
source and mark. That relaxation is precisely what is tested.

## 3. Exact second variation, including every stable mark

For any smooth bounded g, expand the sourcewise relaxed expression
at a constant a by writing a=a_const(1+delta g+O(delta^2)).
Its first variation vanishes IDENTICALLY at every source. Consequently
the O(delta^2) correction inside a and the first-order variation of
nu make no contribution to its second variation. Direct expansion of
the two convex perspectives in R3 gives

    Bcal_w=t_0^p delta^2
      [M^(-1)int P(g-g_w)^2
          -(m-1)^(-1)int mu(Kg-Kg_w)^2]+O(delta^3).       (R4)

For R2, take

    g(y)=cos(omega y), delta=-(1-p)epsilon E_xi.

To verify the coefficients in R4, the first perspective exponent is
q_*=m/(m-2), and

    (1-p)q_*(q_*-1)/2=1/M,
    (2-p)q(q-1)/2=1/(m-1).

The second-order bracket is nonnegative by conditional variance and
M<m-1. It is exactly the relaxed conditional-noise resource.

Normalize the symmetric stable measure by

    int[1-cos(omega w)]nu_sigma(dw)=|omega|^sigma.

For a centered Gaussian output of variance V define

    T_sigma(V,omega)
      =1+(1-2^(sigma-1))exp(-2V omega^2).

The FULL stable integral is exactly

    int nu_sigma(dw) E_(Y~N(0,V))
                 [cos(omega Y)-cos(omega(Y+w))]^2
        =|omega|^sigma T_sigma(V,omega).                 (R5)

Indeed int(1-cos theta)^2 equals
(2-2^(sigma-1))|omega|^sigma and int sin^2 theta equals
2^(sigma-1)|omega|^sigma. Also
K g(z)=exp(-omega^2/2)cos(omega z). Thus

    int Bcal_w nu_sigma(dw)
      =epsilon^2 t_0^p(1-p)^2 E_xi^2 |omega|^sigma
          [T_sigma(S+1,omega)/M
             -exp(-omega^2)T_sigma(S,omega)/(m-1)]
        +o(epsilon^2).                                  (R6)

All integrals in R6 contain every physical mark. For each fixed
p,S,xi,e,t_0, the functions and their first three epsilon derivatives
are uniformly bounded, with denominators uniformly positive. Near
w=0 their combined relaxed expressions are O(w^2), uniformly on a
smaller epsilon interval; their tails are bounded. The majorant
C min(w^2,1) justifies differentiating through the full stable integral.
No small-mark truncation or unproved high-frequency limit is used.

The exact local covariance Fisher is V_L=2M int P|f'|^2, so

    V_L=epsilon^2 t_0^p E_xi^2 (M/m^2) omega^2
                  [1-exp(-2(S+1)omega^2)]+o(epsilon^2).   (R7)

Here K has unit covariance and L=1, hence kappa=1. Dividing the
two second-variation coefficients yields the particularly simple ratio

    [coefficient of relaxed stable current]/[coefficient of V_L]
       =|omega|^(sigma-2)
          {T_sigma(S+1,omega)
             -[M/(m-1)]exp(-omega^2)T_sigma(S,omega)}
             /[1-exp(-2(S+1)omega^2)].                   (R8)

As xi tends to infinity at fixed p, the bracketed quotient tends to
one. Since sigma<2, R8 tends to zero. For any proposed positive
constant C in the undefective G21 comparison, first choose xi large
and then epsilon sufficiently small. The resulting ACTUAL Gaussian
prior and true bounded field violate

    int Bcal_w nu_sigma(dw)>=C p^(sigma/2)V_L.            (R9)

This refutes only a prior-uniform assertion of R9 for the independently
relaxed receiver. The particular native histories may obey additional
restrictions; they have not been constructed here.

## 4. The broad-Gaussian version fails for the same reason

For an independent W~N(0,r), with any fixed r>0, replace the
stable integral in R4 by the W average. The first square tends to
one as |omega| tends to infinity; the second is multiplied by
exp(-omega^2) and vanishes. Hence its second-variation ratio to
V_L is asymptotic to |omega|^(-2).

In particular the suggested r=b/p, fixed after p is declared, does
not make the UNDEFECTIVE finite-Gaussian estimate
E_W Bcal_W>=C_b kappa^(-2)V_L valid for all such priors.
The failure is not a covariance-tail or a posterior-weight issue.
The independent receiving-height minimization has removed the actual
pre-smoothing high-frequency field variation.

## 5. Why this does not refute the defect-aware DGI route

The exact Fisher formula from R2, without expanding epsilon, gives

    V_L=p(1-p)t_0^p epsilon^2 E_xi^2 omega^2
      *int P[1+epsilon E_xi cos(omega y)]^(p-2)
                                         sin^2(omega y).

For |epsilon|<=epsilon_0<=1/2 this is at most

    C p t_0^p epsilon^2 E_xi^2 omega^2
        <=C p t_0^p epsilon^2,                           (R10)

since omega^2 E_xi^2=lambda^2 xi^2 exp(-lambda xi^2)
is uniformly bounded. The un-subtracted slot mass int P f^2 is
comparable to t_0^p uniformly in xi,epsilon,p. Consequently

    p^(sigma/2)V_L
       <=C p^(1+sigma/2)epsilon^2 int P f^2.              (R11)

The allowed Cp clock is larger than R11. Thus this family does NOT
contradict a comparison with a subtracted Cp kappa^sigma mass term,
and it does not refute DGI's complete physical-current premise. The
relaxed defect-aware estimate remains a possible theorem. The root
identified this distinction before the present source was frozen.

## 6. The exact positive true-receiver surplus remains available

Before relaxation, let Z' be the actual effective receiving height
and Z_*=Z(B/C_w)^(1/(m-1)) its sourcewise relaxed minimizer.
The exact missing positive term is

    p C_w B_m(Z',Z_*),
    B_m(x,y)=x^m-y^m-m y^(m-1)(x-y).                     (R12)

This follows by subtracting the value at the minimizer in the same
convex scalar function. It is on the SAME source and mark and keeps
the actual receiver Z'=(u(z+w)^k+e)^(1/m). The potential agent
independently identified this explicit surplus after the diagnostic.
For m>=2,

    B_m(x,y)>=(x^(m/2)-y^(m/2))^2,

because 2t^(m/2)-m t+(m-2)>=0. In this example the true receiver
contains cos(xi(z+w)) before Gaussian attenuation. This positive
resource is absent from R3. Neither R6 nor R9 places an upper bound
on the original completed physical floor, which retains R12 and
GBF's additional convex change-of-height remainder.

The exact GBF source and audit are preserved. The new conclusion is
the precise limitation of its undefective relaxed sufficient condition,
with the defect-aware and actual-receiver routes left open.
