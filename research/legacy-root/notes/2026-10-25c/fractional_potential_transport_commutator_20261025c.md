# Fractional potential localization retains a principal signed transport commutator

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: exact identities and scoped absorption obstruction, author checked;
independent review pending. This is not a target counterexample.

Primary source inspected in full for the relevant argument: Hao--Zhang,
[arXiv:2609.15534v1, Section 2.1](https://arxiv.org/html/2609.15534v1),
Lemmas 2.3--2.5 and Theorem 2.7, especially (2.14)--(2.23).
Their local occupation proof preserves the forward equation under a
backward Gaussian convolution, bounds a coefficient Fisher term by a
finite-dimensional posterior perspective, and telescopes its smoothing
scales before absorbing a factor proportional to p-1. Applying that
local theorem to a different unknown requires its time/transport and
second-order operators to act on that same unknown. The computation
below checks a proposed fractional-potential replacement of that interface.

## FPT1. Exact commutators, with the two equivalent orders distinguished

Write sigma=2s in (0,2), a=2-sigma, T=partial_t+v dot grad_x, and
D_v^a=(-Delta_v)^(a/2). Let I_v^a=D_v^(-a). First work with Schwartz
functions whose velocity Fourier support stays away from zero; every
multiplier below is then unambiguous. Use Fourier convention in which
grad_x and grad_v have multipliers i xi and i eta. Then

    Fourier(T)=partial_t-xi dot partial_eta,
    Fourier([T,I_v^a]u)=a(xi dot eta)|eta|^(-a-2) uhat,
    [T,I_v^a]u=-a grad_x dot grad_v I_v^(a+2)u.       (FPT1.1)

If P=I_v^a u, so u=D_v^a P, the equivalent inverse-potential identity is

    [T,D_v^a]P=a grad_x dot grad_v I_v^sigma P,
    Fourier([T,D_v^a]P)
                   =-a(xi dot eta)|eta|^(-sigma) Phat. (FPT1.2)

Thus

    T u=D_v^a(TP)+a grad_x dot grad_v I_v^sigma P.    (FPT1.3)

The velocity order of the commutator acting on u in FPT1.1 is sigma-3.
The equivalent term acting on P in FPT1.2 has velocity order 1-sigma.
These are different representations of the same transformation, not
conflicting order conventions.

For general bounded data, a homogeneous Riesz potential can have
low-frequency or spatial-infinity issues, especially a>=d. This probe
does not silently assign a bounded classical potential to every target
solution. A Bessel potential removes that definition problem, but its
exact multiplier no longer gives the homogeneous stable Hessian identity.

## FPT2. Even a fractional-Hessian subclass does not become the local equation

Suppose, in a specified angular-quadratic subclass, the velocity operator
has a representation

    L u=B(t,x,v):D_v^2 P,             P=I_v^a u,      (FPT2.1)

with a uniformly elliptic B. Then the original equation becomes

    D_v^a(TP)+a grad_x dot grad_v I_v^sigma P
                                  =B:D_v^2P+h.     (FPT2.2)

It is not TP=B:D_v^2P+h. Applying I_v^a instead gives

    TP=I_v^a(B:D_v^2P+h)-I_v^a[T,D_v^a]P.           (FPT2.3)

Neither I_v^a nor multiplication by a merely measurable B can be
discarded or commuted through the other. In particular the second-order
expression on the right of FPT2.1 alone does not put P in the local
kinetic theorem's class.

For a concrete algebraic example, a kernel proportional to
(w^T A w)|w|^(-d-sigma-2), with A positive definite and independent of
the increment w, has symbol proportional to

    -|eta|^(sigma-2)[tr(A)|eta|^2+sigma eta^T A eta].

This follows by rotational symmetry from
int_(sphere) theta_i theta_j |e dot theta|^sigma dtheta
=c_(d,sigma)(delta_ij+sigma e_i e_j). Thus it has the form FPT2.1 with
B a positive multiple of tr(A)I+sigma A. An arbitrary measurable radial
coefficient a(t,x,v,w) has no such finite matrix representation.

## FPT3. Exact signed failure of lower-order energy absorption

The commutator C_a=[T,D_v^a] is self-adjoint on the stated Fourier domain,
although T itself is skew in the spatial variables. For real P,

    <P,C_aP>=-a int (xi dot eta)|eta|^(-sigma)
                                                  |Phat|^2 dxi deta. (FPT3.1)

Both signs occur. In d=1 choose a real Schwartz P with Fourier mass in
small balls around (k,n) and (-k,-n), with n>0. The quadratic form is
negative and has size comparable to a k n^(1-sigma)||P||_2^2 for k>0.
Reflect eta while leaving xi unchanged to reverse its sign. Narrowing
the Fourier balls makes the ratio arbitrarily close to the displayed
central multiplier; no periodic multiplication-by-v convention is used.

The velocity Dirichlet energy is comparable to n^2||P||_2^2, so the ratio
of commutator size to this energy is

    a |k|/n^(1+sigma).                               (FPT3.2)

At kinetic frequencies k of order n^(1+sigma), the term has principal
size. Taking n fixed away from zero and k arbitrarily large proves that
there are no constants epsilon,C giving a universal estimate

    |<P,C_aP>|<=epsilon ||grad_v P||_2^2+C||P||_2^2. (FPT3.3)

Indeed the right side stays bounded for L2-normalized tests with eta
near one, while the left side grows linearly in k. The same argument
rules out replacing the right side by any finite collection of
velocity-only Sobolev norms of fixed order. This is a test-functional
obstruction, not a sequence of solutions of the target equation.

## FPT4. Signed physical-time integration is an endpoint identity, not zero

Let P be smooth with sufficient decay and put E(t)=<P,D_v^a P>.
Skew-adjointness of v dot grad_x gives exactly

    dE/dt=2<TP,D_v^aP>+<P,C_aP>,
    int_0^T <P,C_aP>dt
       =E(T)-E(0)-2 int_0^T <TP,D_v^aP>dt.          (FPT4.1)

In particular, under free transport TP=0 the signed commutator integral
is an endpoint difference. Therefore FPT3 is not a disproof of every
time-integrated estimate.

For the transformed equation FPT2.2, however, substitution yields

    dE/dt=2<P,B:D_v^2P+h>-<P,C_aP>.                 (FPT4.2)

The merely measurable nondivergence coefficient B does not make
<P,B:D_v^2P> a signed Dirichlet form: integrating by parts would
differentiate B. For constant B it does have the familiar favorable
sign, but that is an additional restriction. The endpoint identity
therefore does not discharge the full measurable-coefficient transport
term needed for the local theorem's application.

## Exact conclusion and next obligation

The potential transformation has been executed, including its signed
commutator and a genuine physical-time integration check. It does not
produce a local second-order kinetic equation for P, even in the
angular-quadratic subclass. The commutator is not a bounded source or
a lower-order velocity perturbation, and arbitrary radial kernels
introduce a further operator-representation problem.

A viable continuation would require a new estimate for FPT2.2 itself
(including its fractional time/transport factor and signed commutator),
or a nonlocal replacement of the local posterior-information proof.
None of these identities changes the unrestricted target's status.
