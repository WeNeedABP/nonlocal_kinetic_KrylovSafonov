# Kinetic scaling sharpens the dependence on the reference budget

Date: 3 November 2026. Author: /root.
Status: complete auxiliary theorem; independent audit requested.

This is a scaling consequence of the already proved proper-class
regularity theorems. It does not add a coefficient hypothesis to the
unrestricted target. It replaces a large polynomial dependence on the
quadratic-reference budget by the dependence dictated by the spatial
kinetic scale. The forcing term need not acquire that budget factor.

## SBC1. A unit-budget theorem is the only regularity input

Write sigma=2s. Let k(t,x,v,w) be the original increment-even
stable-comparable row and a(t,w) one additive even reference with the
same structural bounds. Use the same quadratic discrepancy b and
classical stopped-test convention as QHT/KQH. Extend the discrepancy
by zero outside the equation domain by setting k=a there, exactly as
in those notes. Assume

    sup_(t,z) E_(R^(t,z)) int_0^h b(t-u,Z_u) du <= B h^theta,
    0<theta<=1, 0<h<=1,                              (SBC1)

including every reference restart. A uniform pointwise budget b<=B
is a special case with theta=1. If the convention for b includes a
reference factor 1/a, use that same convention throughout; scaling
below is identical.

Suppose the following unit-budget statement has been proved for
some exponent

                 0<alpha<sigma/(1+sigma):

for B<=1, every solution on the unit equation cylinder obeys

    ||f||_(C^alpha(Q_inner)) <= C_*(M+H),             (SBC2)

with C_* depending only on the structural parameters, theta and
alpha. No bound for B>1 is needed as an input. The same statement on
fixed interior buffers follows by the identical proof or a fixed
kinetic dilation, as in QHT/VBA.

Then for every B>=0,

    ||f||_(C^alpha(Q_inner))
       <= C [ (1+B^[alpha(1+sigma)/(sigma theta)]) M + H ].
                                                        (SBC3)

Here Q_inner is exactly the target's
(1/2,1) x B_(1/2) x B_(1/2), M is its original bounded exterior
norm and H the original bounded forcing norm. The constant is
independent of B, f and h. In the uniform-budget case theta=1 the
budget exponent is alpha(1+sigma)/sigma, which is strictly below one.

## SBC2. Exact Galilean kinetic scaling

Choose a small structural r_0 in (0,1). Given an upper physical time
t_e>=1/2, x_e,v_e in B_(1/2), and r<=r_0, map the unit cylinder by

    t = t_e-r^sigma+r^sigma t',
    v = v_e+r v',
    x = x_e+r^sigma(t'-1)v_e+r^(1+sigma)x'.          (SBC4)

For r_0 small enough its equation portion lies in the original
equation domain: its times exceed 1/4, its positions lie in B_(3/4),
and its equation velocities lie in B_(3/4). The transformed function
is defined for every v' because the original bounded exterior is
defined for every v. Direct differentiation gives

    (partial_t' + v' dot grad_x') f'
       = r^sigma (partial_t + v dot grad_x) f.

With w=r w', the transformed row and reference are

    k'(t',x',v',w') = k(t,x,v,r w'),
    a'(t',w')      = a(t,r w'),

and the transformed forcing is h'=r^sigma h. The stable measure
satisfies nu(dw')=r^sigma nu(dw). Thus the exact quadratic discrepancy
in the transformed equation region is

                         b'=r^sigma b.              (SBC5)

Set k'=a' outside that region. Its discrepancy is then at most the
right side of SBC5 evaluated along the corresponding original
reference path. This only decreases a nonnegative occupation integral.

The transformed additive reference path, including every restart,
is the image of the original reference over physical elapsed time
r^sigma h. Consequently its Kato modulus satisfies

    kappa'(h)
      <= kappa(r^sigma h)
      <= B r^(sigma theta) h^theta.                 (SBC6)

The reference remains independent of x',v' and retains precisely
the original ellipticity constants and increment evenness. No
original-law action estimate or source-selected row is substituted.

Choose

    r = r_0 min(1, B^[-1/(sigma theta)])             (SBC7)

for B>0, and r=r_0 if B=0. Then B'=B r^(sigma theta)<=1. Applying
SBC2 to the transformed solution gives a unit-budget bound
C_*(M+r^sigma H) on the inner transformed cylinder.

## SBC3. One common local box controls any sufficiently close pair

Take two points of Q_inner and let q be their Euclidean distance.
If q<=c r^(1+sigma), choose the later time as t_e and its position
and velocity as x_e,v_e in SBC4. That point has transformed time
one and transformed position and velocity zero. The earlier point
has

    |1-t'| <= q/r^sigma,
    |v'|   <= q/r,
    |x'|   <= (1+|v_e|)q/r^(1+sigma).

For a fixed small c, both points lie in the closure of the transformed
inner cylinder, and their transformed Euclidean distance is at most
C q/r^(1+sigma). The estimate up to its upper time face follows by
continuity from the open-time estimate: the original function is
classical on this retained interior phase region. This uses no
extra regularity estimate at the original equation boundary.

It follows that

    |f(z)-f(z')|
       <= C (M+r^sigma H) r^[-alpha(1+sigma)] q^alpha.
                                                        (SBC8)

For q>c r^(1+sigma), boundedness gives the same M term directly:
2M<=C M r^[-alpha(1+sigma)] q^alpha. Therefore

    [f]_(C^alpha(Q_inner))
       <= C [ M r^[-alpha(1+sigma)]
                         + H r^[sigma-alpha(1+sigma)] ].
                                                        (SBC9)

The forcing exponent is positive because alpha<sigma/(1+sigma).
Since r<=1 its factor is at most one. Inserting SBC7 and adding
the supremum norm proves SBC3. No covering-number factor occurs:
every close pair has one common unit-budget cylinder.

## SBC4. Immediate unconditional proper-class corollaries

1. VBA gives SBC2 under the uniform per-phase quadratic budget for
   every alpha<sigma/(1+sigma). Hence its stated (1+B^(3/2)) dependence
   can be replaced by

       C_alpha [ (1+B^[alpha(1+sigma)/sigma]) M + H ].

2. KVB gives SBC2 for 0<theta<1 at
   alpha=(1+theta)sigma/[2(1+sigma)]. Its budget exponent therefore
   becomes (1+theta)/(2theta), replacing the deliberately coarse
   polynomial in that note. For theta=1 the first conclusion applies
   with the reference-Kato condition in place of a pointwise budget.

3. More generally, any subsequently verified unit-budget theorem
   for the SAME power-Kato class and an admissible exponent alpha
   inherits SBC3 without repeating its bootstrap at large B.

These corollaries retain all original full-row, bounded exterior,
reference-restart and classical solution hypotheses. None infers
SBC1 from increment evenness and ellipticity alone.

## Exact proof inputs

- QHT, `root_quadratic_reference_classical_holder.md`,
  a86f8a70fe0223cbfd48a9afce1f98c7caff8ee5: row and classical scope.
- KQH, `communication_reference_kato_quadratic_holder.md`,
  e73a5d4ce6ca4801ca17d75a5edf3389830396ff: full reference-restart
  Kato convention and domain extension.
- VBA, `communication_variance_bootstrap_quadratic_holder.md`,
  936cac40116b754cb58a40648755773ddd6a4080: every sub-endpoint exponent
  for the uniform quadratic budget.
- KVB, `communication_kato_variance_bootstrap_holder.md`,
  71004e62d0250ecbdf085528bdcd3e519d48b8aa: its stated unit-budget
  power-Kato exponents and their exact solution scope.
