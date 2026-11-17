# Common-focus receiver overlap and mass-zero spatial-input cancellation

Date: 2026-11-16 UTC. Author: `/root/fourier_contrast`.
Identifier: **FDC26**, version 1.
Status: complete proper-class endpoint lemma; independent audit required.

This note records an elementary common-reference estimate for the
ORIGINAL common-focus law. It explains why the large adjoint spatial
columns in LPF26 can coexist with strong communication of product-born
spatial inputs. The common scalar-focus coefficient class was already
closed for the original Holder target in FPH, by a stronger safe-interval
projective argument. No new target regime is claimed here.

## 1. Exact common-kernel premise

Fix deterministic times S<T and H=T-S>0. Suppose the original kinetic
law on [S,T], with X'=V, has the coefficient form

    q(t,x,v,w)=qbar(t,x+(T-t)v,w).                       (FDC1)

All physical marks and stable tails are retained. Put

    Y_t=X_t+(T-t)V_t.

Pathwise dY_t=(T-t)dV_t, including jumps, and Y_T=X_T.

The premise used below is that this projection has ONE common Markov
transition kernel P_(S,T)(y,dy') for all initial (x,v), with its future
depending on (x,v) only through y=x+H v. This is an actual-law assertion,
not a conclusion from a formal projected generator for an arbitrary
nonunique weak realization.

There are two source-exact ways to supply the premise used here:

1. In the literal finite-interlacing focal constructions, the acceptance
   rule after projection depends only on the current Y and its mark.
   Thus the projected recursion gives one common transition family.
   This is the raw-law principle used in FPH3--4.

2. For the Fourier-measure focal rows used in RPF26 and LPF26, write

       qbar(t,y,w)=a0+epsilon Re int exp(i n.y)b(t,w;n)
                                                Gamma_(t,w)(dn),

   with the exact FMP assumptions, a0>epsilon>=0. For t<T change jump
   variable z=(T-t)w and use the deterministic clock

       a(t)=int_S^t (T-r)^sigma dr.

   In this clock the projected row is
   qbar(t(a),y,z/(T-t(a))), still in the same nonkinetic Fourier-measure
   class with strict reserve and literal mark evenness. FMP existence
   and uniqueness give its common actual kernel through a(T)<infinity.
   Uniqueness identifies the Y projection of the original kinetic law
   with that same family. The zero factor at the single endpoint T
   causes no extra clock interval.

The results below are valid whenever this exact common-kernel premise
has been paid. They do not claim it for a color-conditioned projected
row or for every possible weak realization of an arbitrary Borel qbar.

## 2. Retain the genuinely fresh receiver

At time S let X_S have an arbitrary finite spatial measure mu, and let
V_S have a probability density eta independently of X_S. Then Y_S has
the convolution law

    (mu*eta_H)(dy),    eta_H(y)=H^(-d)eta(y/H).

Consequently the actual terminal spatial law is exactly

    nu_T=P_(S,T)^*(mu*eta_H).                           (FDC2)

For a point spatial input x define the probability measure

    K_x=P_(S,T)^*(eta_H(. - x)dy).                     (FDC3)

No Lebesgue density of K_x is required. All the following comparisons
are comparisons of finite Borel measures.

Use the total variation NORM convention ||nu||_TV=|nu|(R^d), so that
the distance between two probability measures is at most 2. If
eta belongs to W^(1,1)(R^d), contraction by a Markov kernel and the
translation inequality give

    ||K_x-K_x'||_TV
       <=||eta_H(. - x)-eta_H(. - x')||_1
       <=min{2, H^(-1)||grad eta||_1 |x-x'|}.           (FDC4)

For probability spatial inputs mu_0,mu_1, and every coupling pi of them,

    ||P^*(mu_0*eta_H)-P^*(mu_1*eta_H)||_TV
       <=int min{2,H^(-1)||grad eta||_1 |x-x'|}
                                                    pi(dx,dx'). (FDC5)

In particular this is at most H^(-1)||grad eta||_1 W_1(mu_0,mu_1)
when that transport distance is finite. The proof integrates
K_x-K_x' against the SAME coupling pi and then uses FDC4. It does
not bound the two positive spatial columns separately.

Equivalently, for a finite signed spatial input xi of mass zero,

    output=P^*(xi*eta_H).                              (FDC6)

The incoming cancellation is literal. A single frequency-zero
cancellation in an absolute Fourier word bound is not being used
as a substitute for FDC6.

## 3. Student receivers give one common positive measure

Take

    eta(v)=c_(A,d)(1+|v|^2)^(-A),    A>d/2.

Since |grad log eta(v)|=2A|v|/(1+|v|^2)<=A, one has, pointwise,

    exp(-A|x-x'|/H) eta_H(y-x')
       <=eta_H(y-x)
       <=exp(A|x-x'|/H) eta_H(y-x').

A positive kernel preserves these inequalities. Thus

    exp(-A|x-x'|/H) K_x'
       <=K_x
       <=exp(A|x-x'|/H) K_x'.                         (FDC7)

In addition ||grad eta||_1<=A, so the constant in FDC4 can be
replaced by A. FDC7 implies mutual absolute continuity of the
K_x WITH RESPECT TO ONE ANOTHER. It does not imply absolute
continuity with respect to Lebesgue measure.

For two finite positive spatial inputs mu_i supported in B_R(x0),
of masses m_i, let

    nu_i=P^*(mu_i*eta_H).

Then the SAME probability measure K_x0 supplies the lower bound

    nu_i >= m_i exp(-AR/H) K_x0,    i=0,1.             (FDC8)

Their common part therefore has mass at least

    exp(-AR/H) min{m_0,m_1}.                           (FDC9)

This remains valid if the common reference K_x0 itself has a cusp
or is singular. The overlap is relative to an actual common law.

For clarity, a stochastic realization also gives the exact channel
I -> Y_S -> Y_T whenever an immutable initial color I is chosen from
the spatial input and the fresh receiver is independent of (I,X_S).
Here all colors use the SAME P. Conditioning a general projected
kinetic process on a color does not automatically have this property.

## 4. Compatibility with the spatial column obstructions

For each common terminal focus in LPF26, apply FDC4--9 with S=0,
T=1 and the fixed Student receiver used there. The constants are
independent of that construction's mode parameter N and its
Mellin frequency scale M_N.

Thus those original product-born terminal spatial laws can have
arbitrarily large local L2 columns while:

- their point-spatial-input differences are Lipschitz in total
  variation with a uniform constant;
- bounded families of spatial inputs have a common positive
  reference measure of uniformly positive mass.

This is an exact compatibility statement. It does not assert
that the signed difference has an L2 density. A common singular
component can have different bounded weights, and TV contraction
alone supplies no Lebesgue regularity.

In SBO26 the first source is a smooth product, but the entrance law
at a later burst is generally correlated in (X,V). The product
premise cannot be reasserted at every focal switch. Likewise the
spatial comparison at one focus concerns X at that focus; it does
not compare the full phase-state laws needed to continue through
a different subsequent focus.

## 5. What this does not transfer to the native communication gate

The natural ground row has a factor of the form

    Q(t,x,v,w)=q(t,x,v,w) g(v+w)/g(v).

Even if q has FDC1, this ratio generally leaves a separate velocity
dependence. The projected dynamics of Y need not be one common
kernel. FDC1 for the original row therefore does not pay the
corresponding premise for natural source cohorts.

The general original row also allows different focal phases for
different physical marks, or independent x and v dependence.
There is then no one Y to which all source inputs are passed
through a common channel.

The next unresolved task is to retain a useful comparison of
SIGNED or common-reference endpoint laws through such true
multifocal evolution, or to supply an actual native source
decomposition with its receiver and same-law constraints intact.
Replacing either one by separate absolute spatial column bounds
would discard exactly the cancellation in FDC5--6.

## 6. Sources and novelty boundary

- `../../2026-10-28-continuation/focal_kernel_exact_holder.md`,
  FPH source `b76783d4bd6fa256cbd3e6757b4735d948f180ff`.
  FPH1 proves the original target for arbitrary common scalar-focus
  coefficients, uniformly in focal time, using safe-interval projective
  straightening and the raw-law common Markov property. It already
  explains why singular forward behavior at the focus is compatible
  with backward Holder regularity. The present endpoint lemma is not
  an extension of that target class.

- `../../2026-10-28-continuation/normal_focal_kernel_exact_holder.md`,
  NFH source `9e7210dadbf55a100d7afb4a9daf27231bc290d5`.
  The inherited target theorem also covers real normal matrix focal
  coordinates, and a fixed similarity-condition class. FDC here
  deliberately uses one scalar terminal focus and a fresh scalar
  receiver dilation.

- `../../2026-11-16-continuation/notes/fourier_measure_full_activity_martingale_problem.md`,
  FMP source `f61c863c3375a4b1fafcf8c65dceda872340ddc6`,
  with its matched root audit
  `0b02deaf61f031ad5797c7af79dff6864a9435e5`.
  This supplies the actual-law uniqueness used for the explicit
  Fourier-measure focal examples, not a well-posedness claim for
  arbitrary Borel kinetic rows.

- `root_local_positive_fourier_product_column_obstruction.md`,
  LPF26 v1 `89f1761beb8b6e91c92177338718cc3c76fe5108`,
  independently audited in
  `../audits/fourier_audit_local_positive_fourier_product_columns.md`,
  `6de77f18b4fe7849311ce9079b08784f4b6244fd`.

- `root_single_row_smooth_product_local_l2_obstruction.md`,
  SBO26 v1 `45db9856cc1277a358495c30d721c5fd5d5fc668`,
  independently audited in
  `../audits/fourier_audit_single_row_smooth_product_l2_obstruction.md`,
  `cb0cc4dd6ffb0b4b74b788a03f2ca6c488c0f520`.

The proof of FDC2--9 is self-contained once the explicitly stated
common projected Markov kernel is supplied. The unrestricted
mathematical target remains unresolved.
