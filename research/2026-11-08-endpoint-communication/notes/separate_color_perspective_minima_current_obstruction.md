# Separate colored perspective minima have too little Gaussian dissipation

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: FQS. Status: exact auxiliary obstruction for the exponent-one
perspective quotient, including a positive-copy realization; independent
audit requested. It is not a native TSC or target counterexample.

## 1. The repair being tested

FQM proves that minimizing a finite mark-weighted quadratic perspective
over rows preserving one full forward action commutes monotonically with
Gaussian copying. A common row preserving BOTH colors can cease to exist
after copying. Allow instead a separate structural even row for each color.
Then feasibility and contraction return, color by color. This note tests
whether the sum of those separate minima pays the full signed current.

Work on the REAL velocity line, with any fixed \(0<\sigma<2\),
\(\nu(dw)=|w|^{-1-\sigma}dw\), and
\[
 c_\sigma=\int(1-\cos w)\nu(dw)>0,\qquad
 \Pi(dw)=c_\sigma^{-1}(1-\cos w)\nu(dw).                 \tag{FQS1}
\]
This is one FIXED even probability measure, equivalent to \(\nu\).
Let \(a_0>0\) be a fixed reference and choose a small \(c>0\). Every
row below has the full stable tail, is even in the mark, and lies in one
fixed positive structural interval. The original full actions are kept,
not just a finite list of moments.

For a positive finite prior \(p_i(v)dv\) and a prescribed full action
\(F_i\), denote the separate minimum by
\[
 E_i=\min_{L_\kappa^*p_i=F_i}
       \int p_i(v)\int|\kappa(v,w)-a_0|^2\Pi(dw)dv,    \tag{FQS2}
\]
with the same structural box and increment evenness as FQM. The forward
constraints are distributions against every compact smooth test.

## 2. An explicitly solvable minimum and its exact Gaussian derivative

For ANY such prior, choose \(c_i\in[-c,c]\) and the row
\[
                    k_i(v,w)=a_0+c_i\cos v,
                    \qquad F_i=L_{k_i}^*p_i.           \tag{FQS3}
\]
This row is the UNIQUE minimizer in FQS2. To see this, test the difference
of the full forward constraints against \(\cos v\), using
\(L_\kappa\cos v=-\cos v\int(1-\cos w)\kappa(v,w)\nu(dw)\).
It gives
\[
 \int p_i(v)\int(k_i-a_0)(\kappa-k_i)\Pi(dw)dv=0.
\]
Hence the exact Pythagorean identity is
\[
 \int p_i\int|\kappa-a_0|^2d\Pi
     =c_i^2\int p_i\cos^2v
          +\int p_i\int|\kappa-k_i|^2d\Pi.             \tag{FQS4}
\]
Testing with \(\cos v\), although not compactly supported, is legal:
multiply by cutoffs tending to one, use the uniform bounded second
derivatives, pair the small marks evenly, and apply dominated convergence
against \(p_i(dv)\min(|w|^2,1)\nu(dw)\).

Let \(S_\eta\) be Gaussian convolution with variance \(2\eta\), and
let \(E_i(\eta)\) be FQS2 for the copied pair
\((S_\eta p_i,S_\eta F_i)\). The exact right derivative at zero is
\[
                E_i'(0+)=-2c_i^2\int p_i(v)\sin^2v\,dv.\tag{FQS5}
\]
This is the actual derivative of the MINIMIZED value, not merely the
energy of a propagated competitor.

For the lower derivative bound put
\(H_i(\eta)=\int S_\eta p_i\cos^2v\). The same cosine test imposes
on every copied feasible row the scalar constraint
\[
 \int S_\eta p_i\int(\kappa-a_0)\cos v\,d\Pi
                                  =c_i e^{-\eta}H_i(0).
\]
Cauchy--Schwarz therefore gives
\[
                E_i(\eta)\ge
                   c_i^2 e^{-2\eta}H_i(0)^2/H_i(\eta). \tag{FQS6}
\]
There is equality at zero. Since
\(H_i'(0)=-2\int p_i\cos(2v)\), the derivative of this lower bound is
\(-2c_i^2\int p_i\sin^2v\). Propagating the original minimizing flux
gives the matching upper derivative by FQM's perspective heat identity.
This proves FQS5, without differentiating a selected minimizer.

## 3. Smooth two-color priors with a positive full signed current

Let \(p\) be the centered Gaussian density of variance one, put
\[
 m=\int p(u)\cos u\,du=e^{-1/2},\qquad f(u)=m-\cos u,
\]
and fix a sufficiently small \(\varepsilon>0\). For a small spatial
scale \(r>0\), let \(s_1=1,s_0=-1\) and
\[
 p_i^r(v)=\frac1{2r}p(v/r)[1+s_i\varepsilon f(v/r)],
 \qquad c_i=s_i c,\qquad k_i(v,w)=a_0+s_i c\cos v.     \tag{FQS7}
\]
These are smooth positive color subprobabilities of mass one half,
because \(\int pf=0\). Their common posterior is
\[
             b_r(v)=\frac{p_1^r(v)}{p_0^r(v)+p_1^r(v)}
                         =\tfrac12[1+\varepsilon f(v/r)].
\]
Set \(F_i^r=L_{k_i}^*p_i^r\). The complete physical signed current is
\[
 C_r=\int[2b_r F_1^r-b_r^2(F_0^r+F_1^r)]dv.          \tag{FQS8}
\]
It includes every mark and every negative square. In particular it is
the two-row expression FQM24, not a positive cross term considered
alone.

Under \(v=ru\), scaling the full stable generator and using duality on
the bounded smooth posterior tests gives
\[
                        r^\sigma C_r\longrightarrow C_*>0.\tag{FQS9}
\]
Here \(C_*\) is the full current for the same undilated priors
\(p_i^1\), with constant rows \(a_0+s_i c\). Its exact expansion is
\[
 C_*=rac{\varepsilon c c_\sigma m}{2}
       -\frac{\varepsilon^2a_0}{4}Q
       -\frac{\varepsilon^3c}{4}R,                     \tag{FQS10}
\]
\[
 Q=\int p(u)\int[f(u+w)-f(u)]^2\nu(dw)du>0,
 \qquad R=\int p(u)f(u)L_\nu(f^2)(u)du.
\]
Both constants are finite, since \(f\) is bounded and smooth. The
quadratic negative term is retained exactly. For instance choose
\[
 \varepsilon\le\min\left\{\frac1{4(1+m)},
        \frac{c c_\sigma m}{2a_0Q},
        \sqrt{\frac{c_\sigma m}{2|R|}}\right\},         \tag{FQS11}
\]
omitting the last constraint if \(R=0\). Then
\(C_*\ge\varepsilon c c_\sigma m/4>0\).

For completeness, the expansion uses
\(\int fL_\nu p=\int pL_\nu f=c_\sigma m\) and
\(2\int pfL_\nu f-\int pL_\nu(f^2)=-Q\).
For FQS9 the rescaled incoming rows are
\(a_0+s_i c\cos(ru)\). They converge to the stated constants.
Transfer the generator to \(2b-b^2\) or \(-b^2\); those tests have
bounded stable generators. Dominated convergence against the fixed
Gaussian color priors proves the limit while retaining the entire
stable tail. No velocity moment of a stable process is invoked.

On the other hand FQS5 gives the exact total quotient dissipation
\[
 -\left.\frac d{d\eta}(E_0^r(\eta)+E_1^r(\eta))\right|_{0+}
       =2c^2\int r^{-1}p(v/r)\sin^2v\,dv
       \le2c^2r^2.                                     \tag{FQS12}
\]
Thus the full current grows like \(r^{-\sigma}\), while the actual
Gaussian derivative of the sum of the separate minimized perspectives
tends to zero like \(r^2\), for the SAME fixed mark weight and structural
interval. A scale-free bound of FQS8 by that dissipation is false.
Even the value itself stays bounded by \(c^2\), so it supplies no
instantaneous structural bound either.

## 4. The data can already be at a strictly positive Gaussian copy age

The preceding derivative is not restricted to an unsmoothed prior.
Fix \(0<\kappa<1/4\), put
\(h_r=\kappa r^2\), \(q=1-2\kappa\), and let \(\phi_s\) denote the
centered Gaussian density of variance \(s\). Write
\[
 \gamma_i=1+s_i\varepsilon m,\qquad \alpha_i=-s_i\varepsilon.
\]
The positive pre-copy priors
\[
 \widetilde p_i^r(v)=\tfrac12\phi_{qr^2}(v)
     [\gamma_i+\alpha_i e^{\kappa/q}\cos(v/(qr))]       \tag{FQS13}
\]
satisfy \(S_{h_r}\widetilde p_i^r=p_i^r\) and have mass one half.
Reduce the fixed \(\varepsilon\) further so that
\(\varepsilon(m+e^{\kappa/q})\le1/4\); then their bracket is
uniformly bounded away from zero.

The elementary Gaussian formula used here is
\[
 S_{h_r}^{-1}[\phi_{r^2}(v)\cos(\xi v)]
       =\phi_{qr^2}(v)e^{h_r\xi^2/q}\cos(\xi v/q),     \tag{FQS14}
\]
on this finite collection of modes; no inverse is asserted on arbitrary
functions. Define the explicit signed function
\[
 \begin{split}
 H_i^r(v)=\tfrac12\phi_{qr^2}(v)\{&\gamma_i e^{\kappa r^2/q}\cos(v/q)\\
   +\tfrac{\alpha_i}{2}[&e^{\kappa(r+1)^2/q}
                             \cos((1+1/r)v/q)\\
                       +&e^{\kappa(r-1)^2/q}
                             \cos((1-1/r)v/q)]\}.
 \end{split}                                                 \tag{FQS15}
\]
Then \(S_{h_r}H_i^r=p_i^r\cos v\). Put
\[
             \widetilde k_i^r(v,w)
                       =a_0+s_i c H_i^r(v)/\widetilde p_i^r(v).
                                                               \tag{FQS16}
\]
For \(0<r\le1\), the ratio in FQS16 is uniformly bounded by a finite
constant depending only on the fixed \(\kappa,\varepsilon\). Choose
the fixed \(c\) sufficiently small that all these rows and the
receiving rows FQS3 lie, for example, in
\([a_0/2,3a_0/2]\). One may choose \(c\) first using a uniform upper
bound for all \(\varepsilon\) below the displayed positivity bound,
then choose \(\varepsilon\) by FQS11. There is no circular scale choice.

The rows are independent of the jump mark, hence even, and include the
full stable tail. Commutation of \(S_{h_r}\) and \(L_\nu\) gives
\[
 S_{h_r}(L_{\widetilde k_i^r}^*\widetilde p_i^r)
                     =L_\nu[p_i^r(a_0+s_i c\cos v)]=F_i^r.\tag{FQS17}
\]
Thus FQS7--12 concern a genuine positive-copy point of full forward
actions of bounded positive rows. Additional Gaussian convolution
corresponds exactly to increasing the original copy age from \(h_r\)
to \(h_r+\eta\). Each separate scalar velocity row has an actual
stable time-change realization. These are separate color laws, or one
law on the extended tagged state, not an untagged common original row.

## 5. What this guard does and does not exclude

The failure is specific to an exponent-one quadratic PERSPECTIVE.
For constant row contrasts its de Bruijn energy only sees spatial
variation of the row, while different color diffusivities can themselves
increase copied prediction. FQS3 makes that limitation survive exact
minimization over the entire forward-action equivalence class.

A density-power functional
\(\int |q-a_0p|^2p^{s-2}\), \(1<s<2\), has additional density-gradient
terms in its Gaussian dissipation and is not refuted by FQS12. Indeed,
writing \(h=q/p-a_0\), its exact heat Hessian is
\[
 2p^s|\nabla h+(s-1)h\nabla\log p|^2
            +(s-1)(2-s)p^s h^2|\nabla\log p|^2.         \tag{FQS18}
\]
The concentrated priors in this note have large density gradients, so
discarding those terms would change the proposed method. That stronger
quotient remains a separate question, with the mark-diagonal and
radius-changing weight costs still explicit.

Nothing here supplies native small source, small common-field variation,
persistent geometric color separation, or the fixed TSC history. The
example is an exact original-current versus minimized-dissipation guard
for the separate-row repair, not a failure of the repository target.

## Dependencies

FQM: `forward_action_convex_quotient_and_colored_copy_gate.md`, blob
`adf32f4b731ff034355e5b2afb07989ad928c2c3`, supplies the fixed-weight
minimum and copied-current conventions. FQS4--6 explicitly solve and
differentiate the minimum, so the obstruction does not rely on an
unproved statement about optimizer regularity. The positive-copy
realization is the finite Gaussian mode calculation FQS13--17.
