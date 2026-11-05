# Scalar normalization cannot turn the aging Gram barrier into bounded storage

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete auxiliary obstruction, author checked; independent review pending.
This refutes one specific attempted removal of QRB's aging cost. It does
not refute PSM, a configuration-dependent correction, a nonlocal entropy
construction, or the original Holder target.

## ANO1. Constant linear-tail reference and a non-collinear configuration

Use d=1 and the constant linear-tail coupling permitted by GPA/LTA, with
equal lower and upper Gaussian slopes. Its centered joint velocity is
an isotropic sigma-stable process on the (N-1)-dimensional centered
subspace: independent scalar Gaussian marks at a common stable clock
give the Levy density c|w|^(-(N-1)-sigma). This also follows directly by
integrating the Gaussian q-density against q^(-1-sigma/2)dq.

Fix integer beta>=2 and a sufficiently large N satisfying the GPA
population condition. In particular beta<N-2. Choose fixed centered
X,V with X and V linearly independent, so S>0 and Delta>0. Such a
configuration can be placed in a fixed bounded phase region by scaling
it once. Let G=T+L_joint denote this reference coupled generator.

As h decreases to zero, F_h=det(S+C_h)^(-beta/2) tends to
U=Delta^(-beta/2)>0. Since a=2/sigma>1, C_h' tends to zero. Thus

    partial_h F_h/F_h ->0,
    T F_h/F_h -> T U/U=0.                             (ANO1.1)

Moreover L_joint F_h converges to the finite L_joint U at this fixed
configuration. Here is the receiving-singularity check. At frozen X,

    Delta=A |Q_X V|^2,

where Q_X is projection onto the (N-2)-dimensional complement of the
constant vector and X. The receiving singular set in centered velocity
space is a line, of codimension N-2. The majorant U(V+w) is locally
integrable across that line exactly when beta<N-2. Near w=0 the base
configuration is non-collinear, so the centered second differences of
F_h have a uniform C2 bound and sigma<2 pays the small-jump integral.
Away from zero, F_h<=U by positive-matrix order. At infinity, splitting
w into its line coordinate and its transverse coordinates shows that
|w|^(-(N-1)-sigma)dist(w,line)^(-beta) is integrable: transverse local
integrability uses beta<N-2, and the stable tail pays the unbounded
line and transverse regions. Dominated convergence therefore applies.

Consequently there exist h_*>0 and a finite C_* such that

    |(G F_h+partial_h F_h)/F_h|<=C_*
                                     for 0<h<=h_*.    (ANO1.2)

This is a statement at one fixed non-collinear configuration, not a
uniform-in-configuration generator bound.

## ANO2. The natural bounded normalization has the wrong aging sign

The natural normalization is

    K_h=(det C_h)^(beta/2) F_h,        0<K_h<=1.

Since det C_h is a structural constant times h^(2a+2),

    (G+partial_h)K_h/K_h
      =beta(a+1)/h+(G+partial_h)F_h/F_h
      =beta(1+2/sigma)/h+O(1)>0                    (ANO2.1)

at the ANO1 configuration for sufficiently small h. Therefore it is
not a supermartingale test when h is the increasing age h_0+t.
The unnormalized aging test F_(h_0+t) still has the favorable sign
proved in QRB/PSM; multiplying by this time-dependent scalar changes it.

## ANO3. No positive scalar rescaling can meet both requirements

More generally, there is no positive C1 function b(h) on (0,h_*] such
that both

    sup_(0<h<=h_*, all S>=0) b(h)F_h(S)<infinity,     (ANO3.1)
    (G+partial_h)[b(h)F_h](S)<=0
                                  for every S       (ANO3.2)

hold, even for the constant reference coupling above.

Indeed, at S=0 the test equals det(C_h)^(-beta/2), so ANO3.1 implies
b(h)<=C h^(beta(a+1)), and in particular b(h)->0. At the fixed positive
S from ANO1, ANO3.2 and ANO1.2 imply

    b'(h)/b(h)<=C_*.

Integrating from h to h_* gives

    log b(h_*)-log b(h)<=C_*(h_*-h),
    b(h)>=b(h_*) exp(-C_* h_*)>0,

contradicting b(h)->0. No monotonicity of b is needed.

Thus bounded scalar normalization cannot simultaneously retain the
aging supermartingale sign and uniformly bound the coincident-start
storage. A successful modification would need additional state-dependent
structure, a paid stopping/selection mechanism, or a different test.
