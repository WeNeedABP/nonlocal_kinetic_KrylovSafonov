# Gaussian observation of the positive collision potential

Version GLP1, 2026-10-24. Written full-class auxiliary candidate;
self-checked, separate review pending. The scope is d=1,
1<sigma<2 and beta=2-sigma. It supplies an exact Gaussian-label
coefficient interface and a conditional entropy rectangle. It does
not establish absorption of the remaining mixed term.

Use BP1--BP2 in `bessel_potential_bridge.md`, including its fixed
large-increment replacement and finite signed source convention. They
give, for an actual nonnegative law mu of mass M<=1,

    T mu=(1/beta) partial_vv(a J_beta mu)+R,
    l<=a<=L,                                          (GLP0.1)

with l=c_1 lambda and L=C_1 Lambda independent of beta in(0,1).
This equation is for the original actual law; the modified tail is
represented in the signed measure R. No new process with an
exponentially decaying tail is substituted for it.

## GLP1 — Pointwise lower bound and finite-measure KL bound

Let G_m be the centered one-dimensional Gaussian of variance m>0,
acting only in velocity, and define phase-space measures

    P=G_m mu,
    Q=G_m(a J_beta mu).

These measures may remain singular in x. Let W have the symmetric
Bessel law J_beta, independent of the original prior. Since EW^2=beta,

    G_m J_beta >= c_(beta,m) G_m,
    c_(beta,m)=E exp(-W^2/(2m))>=exp(-beta/(2m)).        (GLP1.1)

Indeed the ratio at a velocity displacement y is

    E exp(yW/m-W^2/(2m))
      =E[exp(-W^2/(2m))cosh(yW/m)]>=c_(beta,m).

Jensen's inequality gives the final lower bound. Hence, as positive
phase-space measures,

    Q>=l exp(-beta/(2m)) P.                           (GLP1.2)

For finite positive measures write the generalized relative entropy

    D(Q|P)=integral log(dQ/dP)dQ-Q(total)+P(total).

Then Q is absolutely continuous relative to P and

    D(Q|P)<=M[H_(l,L)+L beta/(2m)],
    H_(l,L)=max_(r in[l,L]) [r log r-r+1].              (GLP1.3)

Here is a direct data-processing proof, including the coefficient's
correct evaluation point. On variables (x,v_0,w,z), compare the two
finite joint measures

    dPi_0=mu(dx,dv_0) J_beta(dw) G_m(z-v_0)dz,
    dPi_1=mu(dx,dv_0) J_beta(dw)
                        a(x,v_0+w)G_m(z-v_0-w)dz.

Their (x,z) marginals are P and Q. The Gaussian measures are mutually
absolutely continuous, and l<=a<=L, so Pi_1<<Pi_0. Conditional on
(x,v_0,w), integration of the Gaussian log-likelihood ratio under Pi_1
gives exactly w^2/(2m), multiplied by a(x,v_0+w). Therefore

    D(Pi_1|Pi_0)
      =integral mu J_beta
          [a log a-a+1+a w^2/(2m)]
      <=M[H_(l,L)+L beta/(2m)].

Conditional Jensen for the marginal Radon--Nikodym derivative proves
D(Q|P)<=D(Pi_1|Pi_0). This is the finite-mass log-sum inequality; it
does not presume a density of mu in either coordinate or an L2
Radon--Nikodym bound.

In particular, if m=kappa beta with fixed kappa>0, both

    Q/P>=l exp(-1/(2kappa)),
    D(Q|P)<=M[H_(l,L)+L/(2kappa)]                      (GLP1.4)

are uniform as beta tends to zero. No pointwise upper bound on Q/P is
claimed or needed. The total mass of Q is between lM and LM.

## GLP2 — Auxiliary coefficient energy without an L2 moment assumption

Use the original GP Gaussian S_h, with its diffusion operators B_h,M_h,
where B_h<=M_h and the vertical Schur complement of B_h is c/18.
At each physical time define

    p_h=S_h P,  q_h=S_h Q,  b_h=q_h/p_h.

Convolution preserves GLP1.2, so

    b_h>=b_*:=l exp(-beta/(2m)).                       (GLP2.1)

Both measures evolve under the same auxiliary Gaussian flow. The
relative-entropy identity is

    -partial_h D(q_h|p_h)
      =integral (p_h/b_h)
                  (grad b_h)^T D_(B_h) grad b_h.

The mass corrections in generalized KL have zero h derivative. The
usual positive-density truncation proves this identity in integrated
form from finite initial relative entropy; no boundedness of b_h is
assumed. Data processing and the Schur complement therefore give

    integral_epsilon^1 integral
          p_h |partial_v b_h|^2/b_h dz dh
       <=(18/c) M[H_(l,L)+L beta/(2m)].                (GLP2.2)

This is precisely the coefficient-error budget needed for the local
positive-potential collision. It uses KL, rather than a Pearson or
inverse-moment estimate.

## GLP3 — Exact local mixed flux and the conditional rectangle

The fixed Gaussian label has posterior mean q_label=-m partial_v p_h.
Its transport commutator is local. Applying G_m and S_h to GLP0.1 gives

    T p_h=(1/beta)partial_vv(b_h p_h)
            +(M_h-c partial_vv)p_h
            -m partial_xv p_h+S_h G_m R.              (GLP3.1)

All Gaussian variance conventions here use variance m, so the mixed
coefficient is m, not 2m. This also follows directly from the multiplier
exp(-m eta^2/2).

For the modified entropy H(p)=integral(1+p)log(1+p), its local collision
term satisfies

    integral log(1+p) partial_vv(bp)
      <=-(1/2)integral b |p_v|^2/(1+p)
            +(1/2)integral p |b_v|^2/b.                (GLP3.2)

Indeed, integrate once in v and use Young's inequality on
p b_v p_v/(1+p); the error p^2|b_v|^2/[b(1+p)] is at most p|b_v|^2/b.
This is an integrated coercive inequality. Truncation first and
GLP2.2 justify it when the separate untruncated terms are not initially
known finite, exactly as in the existing common-flow entropy argument.

The total observation Gaussian has vertical conditional variance at
least m. Gaussian score contraction therefore bounds

    integral |(p_h)_v|^2/(1+p_h)
       <=integral |(p_h)_v|^2/p_h<=M/m.                (GLP3.3)

The finite signed source and initial trace are treated with the same
convention and bounded-entropy-derivative argument as repaired PP3 and
GP4. For initial mass at most one and mass at most one at each physical
time, integrating the physical/auxiliary rectangle yields

    integral_0^T H(p_epsilon(t))dt
      +(1/(2beta))integral_0^T integral_epsilon^1 integral
             b_h |(p_h)_v|^2/(1+p_h) dz dh dt
      <=C_c(1+T+||R||_TV)
         +(cT/m)
         +(9T/(beta c))[H_(l,L)+L beta/(2m)]
         +m integral_0^T integral_epsilon^1 integral
             (p_h)_v (p_h)_x/(1+p_h) dz dh dt.         (GLP3.4)

The Gaussian density bound gives the required integrable logarithmic
initial and source costs. GLP2.2 supplies the displayed coefficient
error. The retained M_h diffusion dominates the auxiliary B_h energy;
GLP3.3 pays the negative pure-velocity Gaussian commutator. Thus the
only unestimated term in this rectangle is the signed LOCAL mixed
derivative at the end.

For m=kappa beta, GLP1.4 gives a uniform positive lower bound on b_h
and a uniform initial KL budget. The explicit factors 1/beta and 1/m
in GLP3.4 have not disappeared: no uniform-in-beta final entropy bound
or absorption is asserted from those coefficient facts alone.

## GLP4 — Exact remaining obligation

The Gaussian label replaces the Bessel resolvent mixed flux by the
ordinary mixed Fisher term m p_v p_x/(1+p), and it gives both a
pointwise positive coefficient lower bound and a common-flow KL budget
for the full radial positive potential. These are unconditional
coefficient/interface statements for the indicated actual laws.

The physical operator in GLP3.1 is not a positive local diffusion on
arbitrary functions: its x-v cross term has no accompanying pure x
diffusion before auxiliary smoothing. Any proposed absorption must
retain the actual Gaussian-observation structure or use a proved
physical-time compensator. The current note supplies neither. The
unrestricted projected-occupation and Holder conclusions remain open.
