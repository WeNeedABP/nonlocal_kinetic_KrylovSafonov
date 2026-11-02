# Uniform fine-face stability for arbitrary bounded old coefficients

Date: 2026-11-02. Author: `/root/stable_diagnostic`.
Status: exact common-observation lemma and covariance-shell consequence;
independent audit requested. The actual physical/current normalization
is not supplied by this note.

## UCF1. A coefficient-uniform conditional-expectation identity

Let mu be a finite positive measure on phase space, nu=r mu with
0<=r<=K<infinity, and f a Lipschitz function on [0,K]. Zero mu mass
is trivial; otherwise expectations below mean integration against
mu and the independent observation noise, without normalization.
Let Y be any common observation of the latent state Z. Define

    r_Y=E_mu[r(Z)|Y], B_Y=E_mu[B(Z)|Y],

where B is ANY bounded scalar or finite-dimensional matrix field.
The observed old-coefficient perspective is

    Q_B(Y)=integral m_Y f(r_Y) B_Y
          =E_mu[B(Z) f(E_mu[r(Z)|Y])].             (UCF1)

Consequently

 |Q_B(Y)-integral f(r)B dmu|
   <=||B||_infinity Lip(f)
            E_mu|E_mu[r(Z)|Y]-r(Z)|.              (UCF2)

The right side does not involve any derivative, modulus of continuity,
or choice of B. In particular it is uniform over an arbitrary family
B_q, even when q selects indefinitely oscillating coefficients.
For old linear heat potentials one takes f(r)=r^p or the corresponding
augmented power; these are Lipschitz at every fixed finite cap. The
same statement applies after the fixed rational velocity observation:
that observed old measure and ratio are then the latent mu and r,
while each already observed coefficient remains uniformly bounded.

## UCF2. Uniformity over compact small observation families

For additive observations Y=Z+E_a, independent of Z, assume the
noises tend to zero in probability uniformly over their angular or
other nuisance parameter a. Then

    sup_a E_mu|E_mu[r(Z)|Y]-r(Z)| ->0.             (UCF3)

To prove it choose a bounded uniformly continuous g with
integral|r-g|dmu arbitrarily small. Conditional Jensen gives

 E|r-E[r|Y]|<=2 E|r-g(Y)|
    <=2 integral|r-g|dmu+2 E|g(Z)-g(Z+E_a)|.

The second term tends to zero uniformly in a by uniform continuity,
the boundedness of g and uniform convergence in probability of the
noise. Bounded continuous compactly supported functions are dense
in L1(mu), so the approximation is available even when mu is singular.

For kinetic Gaussian covariances D_epsilon A D_epsilon with A in a
bounded positive-semidefinite set, the convergence is uniform,
including rank-one lateral covariance faces. An additional independent
spatial Student noise tending to zero has the same property, provided
the SAME background is held fixed in any covariance differentiation.
Random future covariances are allowed when their smallness in
probability is uniform over the displayed nuisance parameters.

Combining UCF2--3 gives one modulus omega(epsilon)->0, depending on
the fixed capped pair and f but NOT on B, such that

    |Q_B(D_epsilon A D_epsilon)-c_B|
       <=||B||_infinity omega(epsilon),
    c_B=integral f(r)B dmu.                        (UCF4)

Thus a coefficient B_epsilon need not converge at all: every angular
face at that scale approaches the SAME bounded, possibly oscillating
baseline c_(B_epsilon). Only equality of the coefficient used on those
faces is required. Different coefficients on different angular faces
are not covered by this statement.

## UCF3. A fixed-ratio covariance shell freezes its coefficient

Use CCF/CCC's scalar d=1 cone coordinates, nu=3 beta+3,
m_*=nu-beta, and fix kappa>1. At each epsilon choose an arbitrary
coefficient B_epsilon with norm at most one. FREEZE this coefficient
throughout the entire covariance shell

    A_epsilon={epsilon<phi(S)<kappa epsilon, S>0}.

Let q_epsilon(S)=Q_(B_epsilon)(S). Its covariance derivative is taken
with B_epsilon and the underlying capped pair fixed. Whenever CCF's
weak divergence theorem and lateral traces apply, UCF4 and the exact
constant-field cancellation in CCF3 give

 |integral_(A_epsilon) phi(S)^(-m_*)
                         partial_y q_epsilon(S) dS|
          <=C_(beta,kappa) omega(kappa epsilon) ->0. (UCF5)

Indeed subtract the constant c_(B_epsilon) BEFORE applying the weighted
divergence theorem. Its divergence is zero. Every normalized radial,
lateral and bulk flux of the remaining field is bounded by its common
angular supremum omega(kappa epsilon); all shell weights have finite
total size depending only on beta,kappa. No derivative of B_epsilon
with respect to epsilon is ever introduced. There is also no Dini
integral or limit of c_(B_epsilon) in this finite-ratio assertion.

Equivalently, with an unweighted shell divergence one obtains

 epsilon^(beta-nu) |integral_(A_epsilon)
                           partial_y q_epsilon(S)dS|
                        <=C_(beta,kappa) omega(kappa epsilon). (UCF6)

If time s is present and the capped ratios and masses admit the usual
fixed-h integrable domination, these conclusions hold after integrating
in s by dominated convergence. The modulus need not be h-uniform:
the auxiliary covariance is removed first at each fixed h.

## UCF4. Exact application limits

This sharpens CCC's coefficient caveat. A scale-dependent old row can
oscillate, but boundedness alone is enough to synchronize different
small covariance observations of ONE such row, because it is the
fixed old/recent ratio that is approximated in UCF2. No coefficient
regularity or coefficient fine limit is needed for this synchronization.

It does NOT justify differentiating q(S) when the chosen coefficient
itself changes with phi(S). A valid use freezes B_epsilon on each
shell as in UCF3, or otherwise retains its coefficient derivative.
Nor does it telescope endpoint potentials with B_epsilon on one face
and B_(kappa epsilon) on another: their baselines can differ by O(1).

The shell normalization still carries the CCF degree beta. A physical
entropy/current rectangle must actually provide that factor, use
the same fixed coefficient on its paired covariance faces, and retain
the Fisher and temporal/source terms. UCF5 alone is not a signed
physical-current estimate, a replacement of the actual clock law by
an arbitrary covariance average, or a resolution of the target.
