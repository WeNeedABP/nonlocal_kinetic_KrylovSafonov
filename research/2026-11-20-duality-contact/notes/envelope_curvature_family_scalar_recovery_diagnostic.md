# QFD35 — A scalar curvature-family diagnostic for envelope recovery

20 November 2026. Author: `/root/envelope`.
**Direct scalar construction.** This is not a classical kinetic solution
or a counterexample to the target.

DCP35 and ETQ35 expose a curvature parameter kappa and a contact-loss
combination m-kappa partial_kappa m. It is tempting to use only that
combination, monotonicity/concavity in kappa, and small initial deficit
to control the unsmoothed limit kappa->infinity. The construction below
shows exactly why those scalar resources alone do not suffice.

Fix 0<a<1, p=1-a, C>0, and 0<alpha<1. Put

    g(t)=[a C alpha^p t/(1-alpha)^p]^(1/a),       t>=0,
    m(t,kappa)=min(1,alpha+kappa g(t)),          kappa>=0.  (Q1)

For every fixed t, m is nondecreasing and concave in kappa, and it lies
between alpha and one. For every finite kappa,

    m(0,kappa)=alpha.

At all differentiability points in the unsaturated region,

    partial_t m=kappa g'(t),
    m-kappa partial_kappa m=alpha,
    g'=C alpha^p g^p/(1-alpha)^p.

Since kappa g<=1-alpha there,

    partial_t m
       =C alpha^p kappa g^p/(1-alpha)^p
       <=C alpha^p kappa^a
       =C kappa^a(m-kappa partial_kappa m)^(1-a).          (Q2)

In the saturated region, partial_t m=0 and partial_kappa m=0, so Q2 also
holds. The transition curve has planar measure zero. The function is
locally Lipschitz in (t,kappa), and Q2 holds almost everywhere, including
the zero-time derivative by the right-continuous extension if desired.

Nevertheless, for every t>0,

    lim_(kappa->infinity)m(t,kappa)=1.                    (Q3)

Thus this exact scalar differential inequality, even supplemented by
concavity, monotonicity, and small initial deficit for EVERY finite
curvature, permits complete loss in the infinite-curvature limit.

The construction does not include the original full PDE, the retained
receiving gap, or contact geometry. Those are possible additional resources.
It only rules out recovering the target from the displayed scalar
curvature-family inequality alone. ETQ's time-dependent curvature estimate
retains its correct finite-parameter scope.
