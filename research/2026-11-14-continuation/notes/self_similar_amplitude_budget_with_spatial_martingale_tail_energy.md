# Self-similar amplitude budgets with spatial martingale tail energy

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **SMT**, version 1.
Status: positive frozen-prior extension of SAC at gamma=1.
Independent audit requested. Arbitrary measurable phase labels and
the native gamma>1 entropy fine face remain open.

This extends SAC from c(v) to a phase label with a specified finite
spatial cylinder-martingale cost. The prefix-dependent velocity means
do not create an additional depth loss: Jensen in the SAME positive
amplitude-gap quadratic form pays all of them by the terminal L2
norm. Only the unresolved spatial tail contributes the displayed
martingale-tail cost.

## 1. Exact hypotheses and statement

Use SAC v1 verbatim for the spatial self-similar probability m_x,
strong separation, maps S_i(x)=a_i+r_i x without rotations,
0<r_min<=r_i<=r_max<1, bounded-support velocity probability m_v,
0<kappa_0<kappa_1, and finite H. The velocity measure may be singular.
Set mu=m_x tensor m_v and let c=c(x,v) be any real Borel label with
|c|<=B.

Let C_n(X) be its depth-n spatial cylinder, with C_0 the root, and
define

    c_n(X,v)=E[c(X,v)|C_n(X)],
    D_x(c)=sum_(n>=0) int |c-c_n|^2 dmu.                (SMT1)

The conditional expectation is in X alone, with v retained as an
argument. Equivalently it is the conditional expectation given the
depth-n cylinder and V in the product probability space. Suppose
D_x(c)<infinity. For the exact quadratic projected potential

    V_c(h,kappa)=int [P_(kappa h^(sigma+1))push_h(c mu)]^2
                           /[P_(kappa h^(sigma+1))push_h mu],
    push_h(x,v)=x+hv,

one has

    int_0^H [V_c(h,kappa_0)-V_c(h,kappa_1)]dh/h
                           <=C [B^2+D_x(c)].          (SMT2)

The constant depends only on SAC's fixed structural data. In
particular it is independent of any lower h cutoff. The original
c(v) theorem is the case D_x(c)=0.

## 2. The same positive gap form on velocity labels

For u in SAC's fixed compact interval U and a>0, let T_(u,a) be
conditional expectation of a velocity label b(V), under the fixed
product prior m_x tensor m_v, given

    Y=X'+uV+S_a.

It is a contraction from L2(m_v) to L2 of this output probability.
Its squared norm is SAC's F_b(u,a). On the common Hilbert space
L2(m_v), write B_(u,a)=T_(u,a)^*T_(u,a). The output spaces may
depend on a; the operators B_(u,a) nevertheless act on this ONE
fixed input space. Stable convolution data processing gives

    0<=B_(u,a_1)<=B_(u,a_0)<=Id,  a_0<a_1.

For a spatial cylinder C set

    A_C(u)=B_(u,kappa_0 ell_C u^(sigma+1))
                          -B_(u,kappa_1 ell_C u^(sigma+1)). (SMT3)

This is a positive contraction. It depends on C only through its
scale ell_C. Its residual spatial prior is always m_x, not the
original X conditioned on a particular cylinder. SAC's branchwise
Stieltjes-overlap argument gives, on EVERY infinite spatial branch,

    sum_(C on branch) <b,A_C(u)b> <=N_*||b||_L2(m_v)^2
                                                   for every b. (SMT4)

This is a quadratic-form statement. It follows from the bounded
overlap of the scalar amplitude intervals for each fixed test b;
no commutation of the operators B_(u,a) is being assumed.

## 3. Prefix velocity means have a uniform total budget

Let

    c_C(v)=E[c(X,v)|X in C].

Since A_C(u) is fixed when the cylinder C is fixed and acts on
the v variable only, Hilbert-space Jensen gives exactly

    <c_C,A_C(u)c_C>
       <=E[<c(X,.),A_C(u)c(X,.)>|X in C].              (SMT5)

The X averaged on the right is the ORIGINAL terminal spatial
variable in that cylinder. It must not be confused with the
independent residual X' used to DEFINE A_C(u).

Multiply by the actual cylinder probability w_C and sum over all
nonroot words. Tonelli and SMT4 applied on the branch of each
terminal X give

    sum_C w_C <c_C,A_C(u)c_C>
       <=int sum_(C prefix of X)
                 <c(X,.),A_C(u)c(X,.)> dm_x(X)
       <=N_* int |c|^2 dmu.                           (SMT6)

This pays the entire prefix-mean part. It permits unequal fixed
contraction ratios and does not ask the c_C functions to agree
between cylinders or depths. The SAME gap form SMT3 and the
branchwise scale overlap are the essential ingredients.

## 4. The spatial residual costs exactly its tail energy

Conditional on a revealed cylinder C, scale the output as in SAC.
The full label on the residual product space is

    c_C^full(x',v)=c(a_C+ell_C x',v)
                 =c_C(v)+e_C(x',v).

Its two-amplitude potential gap is a nonnegative quadratic form
on L2(m_x tensor m_v). It is bounded above by the identity form.
The elementary inequality for any positive quadratic form therefore
gives

    Gap(c_C^full)<=2 Gap(c_C(v))+2||e_C||_L2(mu)^2.    (SMT7)

Here Gap(c_C(v)) is precisely <c_C,A_C(u)c_C>, with the same
operator as SMT3. The residual norm is

    ||e_C||^2=E[|c-c_C|^2|X in C].                    (SMT8)

The stopping-line age range for C is
u in [1/C_0,1/(C_0 r_final(C))) and is contained in U.
Integrating its nonnegative residual bound and summing words yields

    sum_C w_C int_(its u interval) ||e_C||^2 du/u
       <=log(1/r_min) sum_(n>=1) int |c-c_n|^2 dmu
       <=log(1/r_min) D_x(c).                         (SMT9)

The prefix-mean part is bounded by SMT6 integrated over U.
The cost of revealing the coarse cylinder remains SAC8: every
conditional label is bounded by B, so its posterior variance cost
is at most 4B^2 times the actual decoding failure probability.
That probability is O(h), including the whole stable tail. Its
dh/h integral and the coarse h interval are finite as before.
Combining these terms proves SMT2.

## 5. Equivalent cost and concrete regularity cases

Strong separation makes the spatial cylinder filtration generate X.
Thus c_n converges to c in L2(mu). If Delta_n=c_n-c_(n-1),
orthogonality and nonnegative Tonelli give

    D_x(c)=sum_(n>=1) n ||Delta_n||_L2(mu)^2.           (SMT10)

This is a weighted spatial martingale energy, not merely the usual
finite total martingale square variation. A bounded measurable label
can have infinite SMT10. A label depending on at most N spatial
digits has D_x(c)<=N||c-c_0||^2, with that N dependence retained.

If c is uniformly eta-Holder in x, 0<eta<=1, with constant L, then
for D_K=diam(K)

    ||c-c_n||^2<=min(4B^2,L^2 D_K^(2eta)r_max^(2eta n)). (SMT11)

Consequently SMT2 is finite. For fixed eta and maps, summing the
minimum gives the useful bound

    D_x(c)<=C_(eta,maps) B^2
                          [1+log_+(L D_K^eta/B)]       (SMT12)

when B>0; B=0 is trivial. Thus fixed-stage smooth phase labels
have only a logarithmic complexity cost in their spatial Holder
constant here. That constant can still diverge along a native
classical approximation and is not being treated as structural.

## 6. Mollification and exact gamma=1 scope

SAC's uniform spatial-mollification argument also applies if the
label c(X,V) is CARRIED with the original latent pair while the
observed spatial coordinate becomes X+epsilon Z. Equivalently,
on the mollified phase prior the effective label is

    c_epsilon(x,v)=E[c(X,V)|X+epsilon Z=x,V=v].

The total output and numerator are then both convolved with the
same psi_epsilon, so SAC14--16 apply directly to SMT2. This is
not a claim about substituting the different label c(X+epsilon Z,V)
without an additional comparison. For c(v) the distinction disappears.

Every potential in this note has gamma=1: it is int Q^2/p and is
quadratic in the bounded label with an input probability norm.
For BSD's gamma>1 potential int Q^2 p^(gamma-2), a revealed cylinder
of probability w_C and spatial scale ell_C contributes the factor

    w_C^gamma ell_C^(-d(gamma-1)).                    (SMT13)

The probability weights used by the branch expectation in SMT6
are therefore no longer the correct weights. Neither SMT2 nor
SAC supplies that entropy fine face. General nonproduct priors,
arbitrary measurable labels without SMT1, and the original native
coefficient-color covariance remain outside the theorem.

Exact dependencies: SAC v1 `db3b43fa486703db4441ba5622aa88b66d6ad825`;
ACP v1 `d84134762ced1ab9b6e4ea7f1757e5dbb52faf50`; their independent
audit `0793cbd629d45cb72439a184a1f0f15b1d393ba5`.

Provenance: root proposed SAC's coarse-cylinder mechanism. This
author derived the terminal-label Jensen bound SMT5--6 and the
finite-tail-energy extension. /root/independent_route independently
reached the same finite-tail scope and observed a complementary
prefix-potential monotonicity argument. The authors coordinated
this single note; the unrestricted intermediate-depth problem is
being investigated separately. Root independently reconstructed
SMT5 and requested the explicit gamma=1 restriction.
