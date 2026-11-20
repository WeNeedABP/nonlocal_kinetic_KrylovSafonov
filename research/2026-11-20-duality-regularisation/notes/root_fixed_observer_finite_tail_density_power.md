# A fixed-observer finite-tail density-power estimate

Date: 20 November 2026. Author: /root.
Identifier: **UFT34**.
Status: exact auxiliary estimate on the actual observed uncoloured law. It is not a phase-density theorem. The critical auxiliary-scale debit and the existing adjoint singularity obstruction are retained.

Inputs read completely: SFG34, **e2ee7ca3bf540b79bc180e7ff3d541058da119d3**, and its audit **2c82a3828f555fc6b1e0fb500a54f68250fdc09c**; the full-population chart FVA34 was communicated by its author and is not used as a black box. The argument below is independent and explicit. The known AVS/TIP adjoint singularity results remain a constraint, not a target counterexample.

## 1. An actual projected candidate step

Let mu be a finite positive measure on the physical phase space R^m. A source z has an even row k_z(w), lambda<=k_z(w)<=Lambda, w in R^d. Fix a physical Gaussian variance theta>0 and a constant linear jump embedding D:R^d->R^m. A candidate proposes W with law gamma_theta, accepts with probability k_z(W)/Lambda, and otherwise leaves the physical phase unchanged. This is precisely the original finite Gaussian mark at candidate rate Lambda; the rejection branch is retained.

Let the common observation be Y=Z+N, where N is independent with any nonnegative probability density K. Its observed density is n=K*mu. At this fixed observation, use the same N before and after the candidate. Conditional on Y=y, let pi_y be the physical-source posterior and put

    a_bar(y,w)=int [k_z(w)/Lambda] pi_y(dz),
    m_bar(y)=int a_bar(y,w) gamma_theta(w)dw.

The projected candidate is the Markov kernel

    R_y = [1-m_bar(y)] delta_y
                    + int a_bar(y,w)gamma_theta(w)delta_(y+Dw)dw. (UFT1)

It acts on the ACTUAL current density n and gives exactly the post-candidate observed density n^+=R n. The construction needs no density of mu, no regularity of the source rows, and no equality of differently coloured source posteriors. At n(y)=0 choose any admissible posterior row; this does not affect Rn. Evenness and lambda/Lambda<=a_bar<=1 are preserved.

## 2. Row and column bounds, with the current operator frozen

The operator R is positive and mass preserving, so its L1 operator norm is one. Writing its forward action explicitly,

    Rf(y)=[1-m_bar(y)]f(y)
       +int gamma_theta(w)a_bar(y-Dw,w)f(y-Dw)dw.  (UFT2)

The incoming column mass is at most

    B:=2-lambda/Lambda.                            (UFT3)

This bound uses translations in the full phase variable and holds even if D is not onto. Consequently ||R||_(infinity->infinity)<=B. More directly, weighted Holder applied to UFT2, followed by integration and the outgoing row identity, gives for 1<p<infinity

    ||Rf||_p^p<=B^(p-1)||f||_p^p.                 (UFT4)

Although R was formed from the current n, it is a fixed linear operator for this estimate. No comparison of the operators belonging to different laws is being made. Applying Holder once more gives

    int n^(p-1)(Rn-n)
       <=[B^((p-1)/p)-1]int n^p.                  (UFT5)

For 1<p<=2 the bracket is at most C(B)(p-1). For the power entropy E_p(n)=int n^p, the candidate tangent therefore obeys

    D E_p(n)[n^+-n]<=C(B)p(p-1)E_p(n).            (UFT6)

All expressions are valid when n belongs to Lp; bounded integrable observation kernels provide that property for finite mu. Floors and finite-domain truncations can be used first if a differentiated entropy is needed.

## 3. The positive SFG tail is kept at its original rate

For a physical Gaussian mixture c_a theta^(-1-a)dtheta, a=sigma/2, split by chi_R(theta)=(1+theta/R^2)^(-L), with any fixed L>0. The genuine tail weight is 1-chi_R. Its candidate rate is

    Lambda c_a int [1-chi_R(theta)]theta^(-1-a)dtheta
                         =C(a,L,Lambda)R^(-sigma). (UFT7)

At the SAME fixed observer n, UFT5 can be integrated in theta. Hence the original tail contribution satisfies

    int n^(p-1) K*[L_(tail)^*mu]
               <=C(p-1)R^(-sigma)int n^p,  1<p<=2. (UFT8)

This retains both accepted and rejected parts and the actual source row at every theta. An equivalent hard cutoff theta>R^2 has the same estimate. There is no dropped negative part or fictitious source-independent acceptance probability.

## 4. What the small factor does and does not say

For a stable kinetic smoothing scale h and R(h)=kappa h^(1/sigma), UFT8 gives the critical debit

    C(p-1)kappa^(-sigma) h^(-1) int n_h^p.         (UFT9)

Plain integration over 0<h<1 diverges even for a smooth nonzero limiting density. A factor p-1 alone does not repair that divergence. Moreover, for the normalized entropy (int n^p-int n)/(p-1), this factor cancels. Its limiting Shannon-entropy tangent is bounded by log(B) times the finite candidate mass, not by a quantity tending to zero with p-1. These facts exclude an automatic local Aleksandrov closure from UFT8 alone.

The actual finite jump may have cancellation much better than UFT9; such a cancellation must be proved with its correct auxiliary profile or entropy boundary terms. It is not furnished by the operator-norm argument. Nor may the argument be applied to two colours using a common projected R without checking their different physical-source posteriors.

Finally, any proposed conclusion uniform as h tends to zero must be checked against the repository's general adjoint phase-singularity results AVS (**5f78f1e140f75db3cb166590e10f0c04935012a6**) and TIP (**b7abc78b0803bb0f6ae612749905890055a0ba1b**). They exclude a generic full-phase adjoint Lq endpoint under the unchanged target hypotheses. UFT is a useful fixed-scale, original-law inequality; it does not remove that obstruction or prove the target theorem.

